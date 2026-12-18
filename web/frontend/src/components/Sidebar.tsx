import { useState } from "react";
import {
  BookOpen,
  GraduationCap,
  MessageSquare,
  Moon,
  Pencil,
  Plus,
  Sun,
  Trash2,
  TrendingUp,
} from "lucide-react";
import type { HermesSession, SaiaStatus } from "../types/api";

interface SidebarProps {
  sessions: HermesSession[];
  activeSessionId: string | null;
  status: SaiaStatus | null;
  theme: "dark" | "light";
  isOpen: boolean;
  onCloseMobile: () => void;
  onNewSession: () => void;
  onSelectSession: (sessionId: string) => void;
  onRenameSession: (sessionId: string, newTitle: string) => void;
  onDeleteSession: (sessionId: string) => void;
  onToggleTheme: () => void;
  onOpenProgress?: () => void;
}

function formatSessionTitle(session: HermesSession): string {
  if (session.title && session.title.trim()) return session.title.trim();
  if (session.preview && session.preview.trim()) {
    const trimmed = session.preview.trim();
    return trimmed.length > 40 ? `${trimmed.slice(0, 40)}…` : trimmed;
  }
  return "Nueva sesión de estudio";
}

export function Sidebar({
  sessions,
  activeSessionId,
  status,
  theme,
  isOpen,
  onCloseMobile,
  onNewSession,
  onSelectSession,
  onRenameSession,
  onDeleteSession,
  onToggleTheme,
  onOpenProgress,
}: SidebarProps) {
  const [editingId, setEditingId] = useState<string | null>(null);
  const [draftTitle, setDraftTitle] = useState("");

  const startRename = (s: HermesSession) => {
    setEditingId(s.id);
    setDraftTitle(formatSessionTitle(s));
  };

  const commitRename = (sessionId: string) => {
    const cleaned = draftTitle.trim();
    if (cleaned) {
      onRenameSession(sessionId, cleaned);
    }
    setEditingId(null);
  };

  return (
    <>
      {isOpen && <div className="sidebar-backdrop" onClick={onCloseMobile} />}
      <aside className={`sidebar ${isOpen ? "sidebar-open" : ""}`}>
        <div className="sidebar-brand">
          <div className="brand-icon">
            <GraduationCap size={20} />
          </div>
          <div className="brand-text">
            <strong>SAIA-HERMES</strong>
            <span>Segundo Docente IA</span>
          </div>
        </div>

        <button
          type="button"
          className="new-chat-btn"
          onClick={() => {
            onNewSession();
            onCloseMobile();
          }}
        >
          <Plus size={17} />
          <span>Nueva sesión</span>
        </button>

        {onOpenProgress && (
          <button
            type="button"
            className="progress-entry-btn"
            onClick={() => {
              onOpenProgress();
              onCloseMobile();
            }}
          >
            <TrendingUp size={16} />
            <span>Mi progreso (0–4)</span>
          </button>
        )}

        <div className="sidebar-section-label">
          <BookOpen size={13} />
          <span>Sesiones de estudio</span>
        </div>

        <div className="session-list">
          {sessions.length === 0 ? (
            <div className="session-empty">
              Aún no hay sesiones guardadas. Inicia tu primera consulta.
            </div>
          ) : (
            sessions.map((s) => {
              const isActive = s.id === activeSessionId;
              const isEditing = editingId === s.id;
              return (
                <div
                  key={s.id}
                  className={`session-item ${isActive ? "session-item-active" : ""}`}
                  onClick={() => {
                    if (!isEditing) {
                      onSelectSession(s.id);
                      onCloseMobile();
                    }
                  }}
                >
                  <MessageSquare size={15} className="session-icon" />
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
                        <Pencil size={13} />
                      </button>
                      <button
                        type="button"
                        title="Eliminar"
                        className="danger"
                        onClick={() => onDeleteSession(s.id)}
                      >
                        <Trash2 size={13} />
                      </button>
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>

        <div className="sidebar-footer">
          <div className="gateway-status">
            <span
              className={`status-dot ${
                status?.gateway_reachable ? "dot-online" : "dot-offline"
              }`}
            />
            <div className="status-meta">
              <span className="status-label">
                {status?.gateway_reachable ? "Motor conectado" : "Motor desconectado"}
              </span>
              <span className="status-sub">
                {status ? `${status.model} · ${status.profile}` : "Verificando…"}
              </span>
            </div>
          </div>

          <button
            type="button"
            className="theme-toggle-btn"
            onClick={onToggleTheme}
            title={theme === "dark" ? "Cambiar a tema claro" : "Cambiar a tema oscuro"}
          >
            {theme === "dark" ? <Sun size={16} /> : <Moon size={16} />}
          </button>
        </div>
      </aside>
    </>
  );
}
