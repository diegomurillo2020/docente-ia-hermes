import { useCallback, useEffect, useRef, useState } from "react";
import { ApprovalModal } from "./components/ApprovalModal";
import { ChatArea } from "./components/ChatArea";
import { EnginePanel } from "./components/EnginePanel";
import { ObsidianMemoryView } from "./components/ObsidianMemoryView";
import { Sidebar } from "./components/Sidebar";
import { StudentInfoView } from "./components/StudentInfoView";
import { api, streamChatMessage } from "./services/api";
import type {
  ChatMessage,
  HermesSession,
  PendingApproval,
  RawSessionMessage,
  SaiaStatus,
  SkillsCatalog,
  StudentStateData,
  TeachingMode,
  ToolActivity,
  WorkspaceTab,
} from "./types/api";

const TOOL_LABELS: Record<string, string> = {
  skill_view: "Consultando especialización",
  skills_list: "Explorando catálogo de materias",
  read_file: "Revisando material y perfil",
  search_files: "Buscando en base de conocimiento",
  execute_code: "Verificando cálculo o código",
  terminal: "Ejecutando verificación técnica",
  memory: "Actualizando memoria Hermes",
  session_search: "Consultando sesiones previas",
  write_file: "Guardando progreso",
  patch: "Actualizando seguimiento",
};

function labelForTool(name?: string): string {
  if (!name) return "Procesando consulta";
  return TOOL_LABELS[name] || name;
}

function mapRawMessages(rows: RawSessionMessage[]): ChatMessage[] {
  const mapped: ChatMessage[] = [];
  for (let i = 0; i < rows.length; i += 1) {
    const r = rows[i];
    if (r.role !== "user" && r.role !== "assistant") continue;
    const text = (r.content ?? "").trim();
    if (!text) continue;
    mapped.push({
      id: String(r.id ?? `hist_${i}`),
      role: r.role,
      content: text,
      timestamp: r.timestamp ?? undefined,
    });
  }
  return mapped;
}

export function App() {
  const [theme, setTheme] = useState<"dark" | "light">(() => {
    const saved = localStorage.getItem("saia_theme");
    return saved === "light" ? "light" : "dark";
  });
  const [activeTab, setActiveTab] = useState<WorkspaceTab>("chat");
  const [vaultDocTarget, setVaultDocTarget] = useState<string | null>(null);
  const [sidebarOpen, setSidebarOpen] = useState(false);

  const [status, setStatus] = useState<SaiaStatus | null>(null);
  const [modes, setModes] = useState<TeachingMode[]>([]);
  const [skillsCatalog, setSkillsCatalog] = useState<SkillsCatalog | null>(null);
  const [studentState, setStudentState] = useState<StudentStateData | null>(null);
  const [isLoadingProgress, setIsLoadingProgress] = useState(false);

  const [sessions, setSessions] = useState<HermesSession[]>([]);
  const [activeSessionId, setActiveSessionId] = useState<string | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [isLoadingMessages, setIsLoadingMessages] = useState(false);
  const [isStreaming, setIsStreaming] = useState(false);
  const [errorBanner, setErrorBanner] = useState<string | null>(null);

  const [selectedMode, setSelectedMode] = useState<string>("AUTO");
  const [selectedSkill, setSelectedSkill] = useState<string>("");
  const [pendingApproval, setPendingApproval] = useState<PendingApproval | null>(null);
  const [isSubmittingApproval, setIsSubmittingApproval] = useState(false);

  const abortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("saia_theme", theme);
  }, [theme]);

  const refreshSessions = useCallback(async () => {
    try {
      const list = await api.listSessions();
      setSessions(list);
      return list;
    } catch {
      return [];
    }
  }, []);

  const refreshStatus = useCallback(async () => {
    try {
      const st = await api.getStatus();
      setStatus(st);
    } catch {
      setStatus(null);
    }
  }, []);

  const refreshStudentState = useCallback(async () => {
    setIsLoadingProgress(true);
    try {
      const st = await api.getStudentState();
      setStudentState(st);
    } catch {
      // Keep last known snapshot
    } finally {
      setIsLoadingProgress(false);
    }
  }, []);

  useEffect(() => {
    void refreshStatus();
    void refreshStudentState();
    api.getModes().then((res) => setModes(res.modes)).catch(() => {});
    api.getSkills().then(setSkillsCatalog).catch(() => {});
    void refreshSessions();

    const timer = window.setInterval(() => {
      void refreshStatus();
    }, 15000);
    return () => window.clearInterval(timer);
  }, [refreshSessions, refreshStatus, refreshStudentState]);

  const loadSession = async (sessionId: string) => {
    setActiveSessionId(sessionId);
    setErrorBanner(null);
    setIsLoadingMessages(true);
    try {
      const raw = await api.getSessionMessages(sessionId);
      setMessages(mapRawMessages(raw));
    } catch (err) {
      setErrorBanner(err instanceof Error ? err.message : "No se pudo cargar la sesión.");
    } finally {
      setIsLoadingMessages(false);
    }
  };

  const handleNewSession = () => {
    abortRef.current?.abort();
    setIsStreaming(false);
    setActiveSessionId(null);
    setMessages([]);
    setErrorBanner(null);
  };

  const handleRenameSession = async (sessionId: string, newTitle: string) => {
    try {
      const updated = await api.renameSession(sessionId, newTitle);
      setSessions((prev) =>
        prev.map((s) => (s.id === sessionId ? { ...s, title: updated.title } : s))
      );
    } catch (err) {
      setErrorBanner(err instanceof Error ? err.message : "No se pudo renombrar.");
    }
  };

  const handleDeleteSession = async (sessionId: string) => {
    try {
      await api.deleteSession(sessionId);
      setSessions((prev) => prev.filter((s) => s.id !== sessionId));
      if (activeSessionId === sessionId) {
        handleNewSession();
      }
    } catch (err) {
      setErrorBanner(err instanceof Error ? err.message : "No se pudo eliminar la sesión.");
    }
  };

  const handleSendMessage = async (text: string) => {
    setErrorBanner(null);

    let targetSessionId = activeSessionId;
    if (!targetSessionId) {
      try {
        const autoTitle = text.length > 48 ? `${text.slice(0, 48)}…` : text;
        const created = await api.createSession(autoTitle);
        targetSessionId = created.id;
        setActiveSessionId(targetSessionId);
        setSessions((prev) => [created, ...prev]);
      } catch (err) {
        setErrorBanner(
          err instanceof Error ? err.message : "No se pudo crear una nueva sesión."
        );
        return;
      }
    }

    const userMsgId = `u_${Date.now()}`;
    const assistantMsgId = `a_${Date.now()}`;

    setMessages((prev) => [
      ...prev,
      { id: userMsgId, role: "user", content: text, timestamp: Date.now() / 1000 },
      {
        id: assistantMsgId,
        role: "assistant",
        content: "",
        activities: [],
        isStreaming: true,
      },
    ]);

    const controller = new AbortController();
    abortRef.current = controller;
    setIsStreaming(true);

    try {
      await streamChatMessage(
        targetSessionId,
        {
          message: text,
          mode: selectedMode !== "AUTO" ? selectedMode : undefined,
          skill: selectedSkill || undefined,
        },
        {
          onDelta: (delta) => {
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsgId ? { ...m, content: m.content + delta } : m
              )
            );
          },
          onToolEvent: (eventType, payload) => {
            const toolName = payload.tool_name || "tool";
            setMessages((prev) =>
              prev.map((m) => {
                if (m.id !== assistantMsgId) return m;
                const list: ToolActivity[] = [...(m.activities ?? [])];
                if (eventType === "tool.started") {
                  list.push({
                    id: `${toolName}_${list.length}`,
                    toolName,
                    label: labelForTool(toolName),
                    status: "running",
                    preview: payload.preview,
                  });
                } else if (eventType === "tool.completed" || eventType === "tool.failed") {
                  const targetIdx = [...list]
                    .reverse()
                    .findIndex((item) => item.toolName === toolName && item.status === "running");
                  const actualIdx = targetIdx === -1 ? -1 : list.length - 1 - targetIdx;
                  const nextStatus = eventType === "tool.failed" ? "failed" : "completed";
                  if (actualIdx >= 0) {
                    list[actualIdx] = {
                      ...list[actualIdx],
                      status: nextStatus,
                      preview: payload.preview ?? list[actualIdx].preview,
                    };
                  } else {
                    list.push({
                      id: `${toolName}_${list.length}`,
                      toolName,
                      label: labelForTool(toolName),
                      status: nextStatus,
                      preview: payload.preview,
                    });
                  }
                }
                return { ...m, activities: list };
              })
            );
          },
          onApprovalRequest: (req) => {
            setPendingApproval({
              runId: req.run_id,
              command: req.command,
              reason: req.reason,
            });
          },
          onCompleted: (finalContent) => {
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsgId
                  ? { ...m, content: finalContent || m.content, isStreaming: false }
                  : m
              )
            );
            void refreshStudentState();
          },
          onError: (msg) => {
            setErrorBanner(msg);
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsgId ? { ...m, isStreaming: false, error: true } : m
              )
            );
          },
          onDone: () => {
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsgId ? { ...m, isStreaming: false } : m
              )
            );
            void refreshStudentState();
          },
        },
        controller.signal
      );
      void refreshSessions();
    } catch (err) {
      if ((err as Error).name === "AbortError") {
        setMessages((prev) =>
          prev.map((m) =>
            m.id === assistantMsgId ? { ...m, isStreaming: false, interrupted: true } : m
          )
        );
      } else {
        setErrorBanner(err instanceof Error ? err.message : "Error de conexión.");
        setMessages((prev) =>
          prev.map((m) =>
            m.id === assistantMsgId ? { ...m, isStreaming: false, error: true } : m
          )
        );
      }
    } finally {
      setIsStreaming(false);
      abortRef.current = null;
    }
  };

  const handleStopStreaming = () => {
    abortRef.current?.abort();
  };

  const handleApprovalDecision = async (choice: "once" | "session" | "deny") => {
    if (!pendingApproval) return;
    setIsSubmittingApproval(true);
    try {
      await api.approveRun(pendingApproval.runId, choice);
      setPendingApproval(null);
    } catch (err) {
      setErrorBanner(err instanceof Error ? err.message : "No se pudo enviar la aprobación.");
      setPendingApproval(null);
    } finally {
      setIsSubmittingApproval(false);
    }
  };

  const handleDeleteMemoryEntry = async (
    source: "user_memory" | "agent_memory",
    index: number
  ) => {
    try {
      await api.deleteMemoryEntry(source, index);
      await refreshStudentState();
    } catch (err) {
      setErrorBanner(err instanceof Error ? err.message : "No se pudo eliminar el recuerdo.");
    }
  };

  const handleStartDiagnostic = () => {
    setActiveTab("chat");
    handleNewSession();
    void handleSendMessage(
      "Hola SAIA-HERMES. Quiero registrar mi ficha académica e iniciar mi diagnóstico inicial (Nivel 0). Pregúntame mi carrera, semestre y asignaturas actuales."
    );
  };

  return (
    <div className="app-shell">
      <Sidebar
        activeTab={activeTab}
        sessions={sessions}
        activeSessionId={activeSessionId}
        status={status}
        theme={theme}
        isOpen={sidebarOpen}
        onCloseMobile={() => setSidebarOpen(false)}
        onChangeTab={(tab) => {
          if (tab !== "graph") setVaultDocTarget(null);
          setActiveTab(tab);
        }}
        onNewSession={handleNewSession}
        onSelectSession={loadSession}
        onRenameSession={handleRenameSession}
        onDeleteSession={handleDeleteSession}
        onToggleTheme={() => setTheme((t) => (t === "dark" ? "light" : "dark"))}
      />

      {activeTab === "chat" && (
        <ChatArea
          messages={messages}
          isLoadingMessages={isLoadingMessages}
          isStreaming={isStreaming}
          status={status}
          modes={modes}
          skillsCatalog={skillsCatalog}
          studentState={studentState}
          selectedMode={selectedMode}
          selectedSkill={selectedSkill}
          onChangeMode={setSelectedMode}
          onChangeSkill={setSelectedSkill}
          onSendMessage={handleSendMessage}
          onStopStreaming={handleStopStreaming}
          onOpenSidebar={() => setSidebarOpen(true)}
          onOpenEngine={() => setActiveTab("engine")}
          onOpenGraph={() => setActiveTab("graph")}
          errorBanner={errorBanner}
          onDismissError={() => setErrorBanner(null)}
        />
      )}

      {activeTab === "graph" && (
        <main className="workspace-main">
          <div className="mobile-top-strip">
            <button
              type="button"
              className="mobile-menu-btn"
              onClick={() => setSidebarOpen(true)}
            >
              Menú
            </button>
          </div>
          <ObsidianMemoryView
            initialDocId={vaultDocTarget}
            onDataChanged={() => void refreshStudentState()}
          />
        </main>
      )}

      {activeTab === "profile" && (
        <main className="workspace-main">
          <div className="mobile-top-strip">
            <button
              type="button"
              className="mobile-menu-btn"
              onClick={() => setSidebarOpen(true)}
            >
              Menú
            </button>
          </div>
          <StudentInfoView
            studentState={studentState}
            isLoading={isLoadingProgress}
            onRefresh={() => void refreshStudentState()}
            onOpenVaultDoc={(docId) => {
              setVaultDocTarget(docId);
              setActiveTab("graph");
            }}
            onDeleteMemoryEntry={(src, idx) => void handleDeleteMemoryEntry(src, idx)}
            onStartDiagnostic={handleStartDiagnostic}
          />
        </main>
      )}

      {activeTab === "engine" && (
        <main className="workspace-main">
          <div className="mobile-top-strip">
            <button
              type="button"
              className="mobile-menu-btn"
              onClick={() => setSidebarOpen(true)}
            >
              Menú
            </button>
          </div>
          <EnginePanel onEngineUpdated={() => void refreshStatus()} />
        </main>
      )}

      <ApprovalModal
        approval={pendingApproval}
        isSubmitting={isSubmittingApproval}
        onDecide={(choice) => void handleApprovalDecision(choice)}
      />
    </div>
  );
}

export default App;
