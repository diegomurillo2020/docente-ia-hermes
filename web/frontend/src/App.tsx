import { useCallback, useEffect, useRef, useState } from "react";
import { ChatArea } from "./components/ChatArea";
import { Sidebar } from "./components/Sidebar";
import { api, streamChatMessage } from "./services/api";
import type {
  ChatMessage,
  HermesSession,
  RawSessionMessage,
  SaiaStatus,
  SkillsCatalog,
  TeachingMode,
  ToolActivity,
} from "./types/api";

const TOOL_LABELS: Record<string, string> = {
  skill_view: "Consultando especialización académica",
  skills_list: "Explorando catálogo de disciplinas",
  read_file: "Revisando material y estado docente",
  search_files: "Buscando en base de conocimiento",
  execute_code: "Verificando cálculo o algoritmo",
  terminal: "Ejecutando verificación técnica",
  memory: "Sincronizando memoria de aprendizaje",
  session_search: "Recuperando contexto de sesiones previas",
  write_file: "Guardando seguimiento académico",
  patch: "Actualizando seguimiento académico",
};

function labelForTool(name?: string): string {
  if (!name) return "Procesando consulta académica";
  return TOOL_LABELS[name] || `Usando ${name}`;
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
  const [sidebarOpen, setSidebarOpen] = useState(false);

  const [status, setStatus] = useState<SaiaStatus | null>(null);
  const [modes, setModes] = useState<TeachingMode[]>([]);
  const [skillsCatalog, setSkillsCatalog] = useState<SkillsCatalog | null>(null);

  const [sessions, setSessions] = useState<HermesSession[]>([]);
  const [activeSessionId, setActiveSessionId] = useState<string | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [isLoadingMessages, setIsLoadingMessages] = useState(false);
  const [isStreaming, setIsStreaming] = useState(false);
  const [errorBanner, setErrorBanner] = useState<string | null>(null);

  const [selectedMode, setSelectedMode] = useState<string>("AUTO");
  const [selectedSkill, setSelectedSkill] = useState<string>("");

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

  useEffect(() => {
    void refreshStatus();
    api.getModes().then((res) => setModes(res.modes)).catch(() => {});
    api.getSkills().then(setSkillsCatalog).catch(() => {});
    void refreshSessions();

    const timer = window.setInterval(() => {
      void refreshStatus();
    }, 15000);
    return () => window.clearInterval(timer);
  }, [refreshSessions, refreshStatus]);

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
          onCompleted: (finalContent) => {
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsgId
                  ? {
                      ...m,
                      content: finalContent || m.content,
                      isStreaming: false,
                    }
                  : m
              )
            );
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
          },
        },
        controller.signal
      );
      void refreshSessions();
    } catch (err) {
      if ((err as Error).name === "AbortError") {
        setMessages((prev) =>
          prev.map((m) =>
            m.id === assistantMsgId
              ? { ...m, isStreaming: false, interrupted: true }
              : m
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

  return (
    <div className="app-shell">
      <Sidebar
        sessions={sessions}
        activeSessionId={activeSessionId}
        status={status}
        theme={theme}
        isOpen={sidebarOpen}
        onCloseMobile={() => setSidebarOpen(false)}
        onNewSession={handleNewSession}
        onSelectSession={loadSession}
        onRenameSession={handleRenameSession}
        onDeleteSession={handleDeleteSession}
        onToggleTheme={() => setTheme((t) => (t === "dark" ? "light" : "dark"))}
      />

      <ChatArea
        messages={messages}
        isLoadingMessages={isLoadingMessages}
        isStreaming={isStreaming}
        gatewayReachable={status?.gateway_reachable ?? true}
        modes={modes}
        skillsCatalog={skillsCatalog}
        selectedMode={selectedMode}
        selectedSkill={selectedSkill}
        onChangeMode={setSelectedMode}
        onChangeSkill={setSelectedSkill}
        onSendMessage={handleSendMessage}
        onStopStreaming={handleStopStreaming}
        onOpenSidebar={() => setSidebarOpen(true)}
        errorBanner={errorBanner}
        onDismissError={() => setErrorBanner(null)}
      />
    </div>
  );
}
export default App;
