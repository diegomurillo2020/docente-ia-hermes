import {
  AlertCircle,
  BookOpen,
  Brain,
  CalendarClock,
  CheckCircle2,
  Edit3,
  RefreshCw,
  Target,
  Trash2,
  UserCheck,
} from "lucide-react";
import type { StudentStateData } from "../types/api";

interface StudentInfoViewProps {
  studentState: StudentStateData | null;
  isLoading: boolean;
  onRefresh: () => void;
  onOpenVaultDoc: (docId: string) => void;
  onDeleteMemoryEntry: (source: "user_memory" | "agent_memory", index: number) => void;
  onStartDiagnostic: () => void;
}

const LEVEL_LABELS: Record<number, { label: string; cls: string }> = {
  0: { label: "No evaluado", cls: "lvl-0" },
  1: { label: "Inicial", cls: "lvl-1" },
  2: { label: "En desarrollo", cls: "lvl-2" },
  3: { label: "Competente", cls: "lvl-3" },
  4: { label: "Avanzado", cls: "lvl-4" },
};

export function StudentInfoView({
  studentState,
  isLoading,
  onRefresh,
  onOpenVaultDoc,
  onDeleteMemoryEntry,
  onStartDiagnostic,
}: StudentInfoViewProps) {
  const profile = studentState?.profile;
  const competencies = studentState?.competencies ?? [];
  const errors = studentState?.recurrent_errors ?? [];
  const goals = studentState?.immediate_goals ?? [];
  const agenda = studentState?.spaced_repetition ?? [];
  const userMem = studentState?.memories?.user_memory;
  const agentMem = studentState?.memories?.agent_memory;

  return (
    <div className="workspace-page">
      <header className="page-header">
        <div>
          <span className="page-eyebrow">Transparencia y Control del Estudiante</span>
          <h1>Mi Información y Progreso</h1>
          <p>
            Todo lo que SAIA-HERMES conoce y recuerda sobre tu perfil académico, niveles
            de competencia (0–4), brechas detectadas y memoria activa.
          </p>
        </div>
        <div className="header-switch-row">
          <button
            type="button"
            className="btn-outline"
            onClick={() => onOpenVaultDoc("student_profile")}
          >
            <Edit3 size={14} />
            <span>Editar ficha</span>
          </button>
          <button
            type="button"
            className="btn-outline"
            onClick={onRefresh}
            disabled={isLoading}
          >
            <RefreshCw size={14} className={isLoading ? "spin" : ""} />
            <span>Actualizar</span>
          </button>
        </div>
      </header>

      <div className="student-info-grid">
        {/* Ficha académica */}
        <section className="info-card">
          <div className="info-card-head">
            <UserCheck size={17} />
            <h2>Ficha Académica</h2>
            <button
              type="button"
              className="link-btn"
              onClick={() => onOpenVaultDoc("student_profile")}
            >
              Ver archivo
            </button>
          </div>

          {!profile || profile.is_template ? (
            <div className="empty-inline-box">
              <p>Aún no se ha registrado tu perfil académico.</p>
              <button
                type="button"
                className="btn-primary-solid"
                onClick={onStartDiagnostic}
              >
                Iniciar diagnóstico inicial
              </button>
            </div>
          ) : (
            <>
              <dl className="profile-dl">
                {profile.alias && (
                  <div>
                    <dt>Nombre / Alias</dt>
                    <dd>{profile.alias}</dd>
                  </div>
                )}
                {profile.institution_career && (
                  <div>
                    <dt>Carrera / Institución</dt>
                    <dd>{profile.institution_career}</dd>
                  </div>
                )}
                {profile.semester && (
                  <div>
                    <dt>Ciclo / Semestre</dt>
                    <dd>{profile.semester}</dd>
                  </div>
                )}
                {profile.goals && (
                  <div>
                    <dt>Meta general</dt>
                    <dd>{profile.goals}</dd>
                  </div>
                )}
                {Object.entries(profile.preferences || {}).map(([k, v]) => (
                  <div key={k}>
                    <dt>{k}</dt>
                    <dd>{v}</dd>
                  </div>
                ))}
              </dl>

              {profile.active_subjects.length > 0 && (
                <div className="chip-row">
                  {profile.active_subjects.map((sub) => (
                    <span key={sub} className="subject-chip">
                      {sub}
                    </span>
                  ))}
                </div>
              )}

              {profile.observations && profile.observations.length > 0 && (
                <div className="observations-box">
                  <strong>Observaciones pedagógicas registradas</strong>
                  <ul>
                    {profile.observations.map((obs, idx) => (
                      <li key={idx}>{obs}</li>
                    ))}
                  </ul>
                </div>
              )}
            </>
          )}
        </section>

        {/* Competencias 0-4 */}
        <section className="info-card">
          <div className="info-card-head">
            <BookOpen size={17} />
            <h2>Competencias (0–4)</h2>
            <button
              type="button"
              className="link-btn"
              onClick={() => onOpenVaultDoc("competency_tracking")}
            >
              Ver matriz
            </button>
          </div>

          {competencies.length === 0 ? (
            <p className="muted-note">Sin competencias evaluadas todavía.</p>
          ) : (
            <div className="competency-list">
              {competencies.map((item, idx) => {
                const lvl = LEVEL_LABELS[item.level] ?? LEVEL_LABELS[0];
                return (
                  <div
                    key={`${item.subject}_${idx}`}
                    className={`competency-card ${item.is_example ? "is-example" : ""}`}
                  >
                    <div className="competency-top">
                      <div>
                        <span className="comp-subject">{item.subject}</span>
                        <h4>{item.competency}</h4>
                      </div>
                      <span className={`level-badge ${lvl.cls}`}>
                        Nivel {item.level} · {lvl.label}
                      </span>
                    </div>
                    <div className="level-bar-track">
                      <div
                        className={`level-bar-fill ${lvl.cls}`}
                        style={{ width: `${Math.max((item.level / 4) * 100, 8)}%` }}
                      />
                    </div>
                    {item.evidence && item.evidence !== "—" && (
                      <p className="competency-evidence">{item.evidence}</p>
                    )}
                    <div className="competency-meta">
                      <span>Última evaluación: {item.last_review}</span>
                      {item.next_review && item.next_review !== "—" && (
                        <span>Próx. repaso: {item.next_review}</span>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </section>

        {/* Errores y Metas */}
        <section className="info-card">
          <div className="info-card-head">
            <AlertCircle size={17} />
            <h2>Brechas Detectadas y Próximas Metas</h2>
          </div>

          {errors.length === 0 ? (
            <div className="ok-inline">
              <CheckCircle2 size={15} />
              <span>No hay errores recurrentes activos.</span>
            </div>
          ) : (
            <div className="error-cards">
              {errors.map((err) => (
                <div key={err.id} className="rec-error-card">
                  <div className="rec-error-head">
                    <span className="code-pill">{err.code}</span>
                    <strong>{err.subject}</strong>
                    <span className="status-pill">{err.status}</span>
                  </div>
                  <p>{err.description}</p>
                </div>
              ))}
            </div>
          )}

          {goals.length > 0 && (
            <div className="goals-box">
              <div className="subhead-icon">
                <Target size={14} />
                <strong>Metas inmediatas acordadas</strong>
              </div>
              <ul>
                {goals.map((g, i) => (
                  <li key={i}>{g}</li>
                ))}
              </ul>
            </div>
          )}

          {agenda.length > 0 && (
            <div className="goals-box">
              <div className="subhead-icon">
                <CalendarClock size={14} />
                <strong>Agenda de repaso espaciado</strong>
              </div>
              {agenda.map((ag, i) => (
                <div key={i} className="agenda-row">
                  <span>{ag.topic}</span>
                  <small>{ag.next_date}</small>
                </div>
              ))}
            </div>
          )}
        </section>

        {/* Memoria Nativa Hermes (USER.md + MEMORY.md) */}
        <section className="info-card">
          <div className="info-card-head">
            <Brain size={17} />
            <h2>Memoria Activa de Hermes</h2>
            <button
              type="button"
              className="link-btn"
              onClick={() => onOpenVaultDoc("user_memory")}
            >
              Abrir en Bóveda
            </button>
          </div>
          <p className="muted-note" style={{ marginBottom: 10 }}>
            Estos bloques se inyectan al inicio de cada conversación. Puedes eliminar
            cualquier dato si deseas corregirlo o ejercer tu derecho al olvido.
          </p>

          {userMem && (
            <div className="mem-subsection">
              <div className="mem-subhead">
                <strong>USER.md (Perfil compacto)</strong>
                <span className="char-budget">
                  {userMem.chars_used} / {userMem.char_limit} chars
                </span>
              </div>
              {userMem.entries.map((entry) => (
                <div key={entry.id} className="mem-pill-row">
                  <span>{entry.text}</span>
                  <button
                    type="button"
                    className="delete-inline-btn"
                    title="Eliminar este recuerdo"
                    onClick={() => onDeleteMemoryEntry("user_memory", entry.index)}
                  >
                    <Trash2 size={13} />
                  </button>
                </div>
              ))}
            </div>
          )}

          {agentMem && (
            <div className="mem-subsection">
              <div className="mem-subhead">
                <strong>MEMORY.md (Estado y metas)</strong>
                <span className="char-budget">
                  {agentMem.chars_used} / {agentMem.char_limit} chars
                </span>
              </div>
              {agentMem.entries.map((entry) => (
                <div key={entry.id} className="mem-pill-row">
                  <span>{entry.text}</span>
                  <button
                    type="button"
                    className="delete-inline-btn"
                    title="Eliminar este recuerdo"
                    onClick={() => onDeleteMemoryEntry("agent_memory", entry.index)}
                  >
                    <Trash2 size={13} />
                  </button>
                </div>
              ))}
            </div>
          )}
        </section>
      </div>
    </div>
  );
}
