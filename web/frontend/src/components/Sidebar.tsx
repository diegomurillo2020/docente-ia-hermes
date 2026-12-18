import { useState } from "react";
import {
  Cpu,
  MessageSquare,
  Moon,
  Network,
  Pencil,
  Plus,
  Sun,
  Trash2,
  UserCheck,
} from "lucide-react";
import type { HermesSession, SaiaStatus, WorkspaceTab } from "../types/api";

interface SidebarProps {
  activeTab: WorkspaceTab;
  sessions: HermesSession[];
  activeSessionId: string | null;
  status: SaiaStatus | null;
  theme: "dark" | "light";
  isOpen: boolean;
  onCloseMobile: () => void;
  onChangeTab: (tab: WorkspaceTab) => void;
  onNewSession: () => void;
  onSelectSession: (sessionId: string) => void;
  onRenameSession: (sessionId: string, newTitle: string) => void;
  onDeleteSession: (sessionId: string) => void;
  onToggleTheme: () => void;
}

function formatSessionTitle(session: HermesSession): string {
  if (session.title && session.title.trim()) return session.title.trim();
  if (session.preview && session.preview.trim()) {
    const trimmed = session.preview.trim();
    return trimmed.length > 36 ? `${trimmed.slice(0, 36)}…` : trimmed;
  }
  return "Sesión sin título";
}

export function Sidebar({
  activeTab,
  sessions,
  activeSessionId,
  status,
  theme,
  isOpen,
  onCloseMobile,
  onChangeTab,
  onNewSession,
  onSelectSession,
  onRenameSession,
  onDeleteSession,
  onToggleTheme,
}: SidebarProps) {
  const [editingId, setEditingId] = useState<string | null>(null);
  const [draftTitle, setDraftTitle] = useState("");

  const startRename = (s: HermesSession) => {
    setEditingId(s.id);
    setDraftTitle(formatSessionTitle(s));
  };

  const commitRename = (sessionId: string) => {
    const cleaned = draftTitle.trim();
    if (cleaned) onRenameSession(sessionId, cleaned);
    setEditingId(null);
  };

  const navItems: { id: WorkspaceTab; label: string; icon: typeof MessageSquare }[] = [
    { id: "chat", label: "Tutoría", icon: MessageSquare },
    { id: "graph", label: "Grafo y Memoria", icon: Network },
    { id: "profile", label: "Mi Información", icon: UserCheck },
    { id: "engine", label: "Motor LLM", icon: Cpu },
  ];

  return (
    <>
      {isOpen && <div className="sidebar-backdrop" onClick={onCloseMobile} />}
      <aside className={`sidebar ${isOpen ? "sidebar-open" : ""}`}>
        <div className="sidebar-brand">
          <div className="brand-monogram">SH</div>
          <div className="brand-text">
            <strong>SAIA-HERMES</strong>
            <span>Cuaderno Docente</span>
          </div>
        </div>

        <nav className="workspace-nav" aria-label="Navegación principal">
          {navItems.map((item) => {
            const Icon = item.icon;
            return (
              <button
                key={item.id}
                type="button"
                className={`nav-tab-btn ${activeTab === item.id ? "active" : ""}`}
                onClick={() => {
                  onChangeTab(item.id);
                  onCloseMobile();
                }}
              >
                <Icon size={16} />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>

        <div className="sidebar-divider" />

        <button
          type="button"
          className="new-chat-btn"
          onClick={() => {
            onNewSession();
            onChangeTab("chat");
            onCloseMobile();
          }}
        >
          <Plus size={15} />
          <span>Nueva conversación</span>
        </button>

        <div className="sidebar-section-label">Historial</div>

        <div className="session-list">
          {sessions.length === 0 ? (
            <div className="session-empty">
              Sin conversaciones previas.
            </div>
          ) : (
            sessions.map((s) => {
              const isActive = activeTab === "chat" && s.id === activeSessionId;
              const isEditing = editingId === s.id;
              return (
                <div
                  key={s.id}
                  className={`session-item ${isActive ? "session-item-active" : ""}`}
                  onClick={() => {
                    if (!isEditing) {
                      onChangeTab("chat");
                      onSelectSession(s.id);
                      onCloseMobile();
                    }
                  }}
                >
                  {isEditing ? (
                    <input
                      type="text"
                      className="session-rename-input"
                      value={draftTitle}
                      autoFocus
                      onChange={(e) => setDraftTitle(e.target.value)}
                      onClick={(e) => e.stopPropagation()}
                      onBlur={() => commitRename(s.id)}
                      onKeyDown={(e) => {
                        if (e.key === "Enter") commitRename(s.id);
                        if (e.key === "Escape") setEditingId(null);
                      }}
                    />
                  ) : (
                    <span className="session-title" title={formatSessionTitle(s)}>
                      {formatSessionTitle(s)}
                    </span>
                  )}
                  {!isEditing && (
                    <div className="session-actions" onClick={(e) => e.stopPropagation()}>
                      <button
                        type="button"
                        title="Renombrar"
                        onClick={() => startRename(s)}
                      >
                        <Pencil size={12} />
                      </button>
                      <button
                        type="button"
                        title="Eliminar"
                        className="danger"
                        onClick={() => onDeleteSession(s.id)}
                      >
                        <Trash2 size={12} />
                      </button>
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>

        <div className="sidebar-footer">
          <button
            type="button"
            className="gateway-status-btn"
            onClick={() => {
              onChangeTab("engine");
              onCloseMobile();
            }}
            title="Cambiar motor LLM"
          >
            <span
              className={`status-dot ${
                status?.gateway_reachable ? "dot-online" : "dot-offline"
              }`}
            />
            <div className="status-meta">
              <span className="status-label">
                {status?.model || "Configurar motor"}
              </span>
              <span className="status-sub">
                {status?.gateway_reachable
                  ? `${status.provider} · listo`
                  : "Gateway desconectado"}
              </span>
            </div>
          </button>

          <button
            type="button"
            className="theme-toggle-btn"
            onClick={onToggleTheme}
            title={theme === "dark" ? "Modo Papel (claro)" : "Modo Grafito (oscuro)"}
          >
            {theme === "dark" ? <Sun size={15} /> : <Moon size={15} />}
          </button>
        </div>
      </aside>
    </>
  );
}
