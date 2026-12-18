import {
  AlertCircle,
  Award,
  BookMarked,
  CalendarClock,
  CheckCircle2,
  History,
  RefreshCw,
  Sparkles,
  UserCheck,
  X,
} from "lucide-react";
import type { StudentStateData } from "../types/api";

interface ProgressDrawerProps {
  isOpen: boolean;
  isLoading: boolean;
  studentState: StudentStateData | null;
  onClose: () => void;
  onRefresh: () => void;
  onStartDiagnostic: () => void;
}

const LEVEL_META: Record<number, { label: string; badgeClass: string }> = {
  0: { label: "No evaluado", badgeClass: "lvl-0" },
  1: { label: "Inicial", badgeClass: "lvl-1" },
  2: { label: "En desarrollo", badgeClass: "lvl-2" },
  3: { label: "Competente", badgeClass: "lvl-3" },
  4: { label: "Avanzado", badgeClass: "lvl-4" },
};

export function ProgressDrawer({
  isOpen,
  isLoading,
  studentState,
  onClose,
  onRefresh,
  onStartDiagnostic,
}: ProgressDrawerProps) {
  if (!isOpen) return null;

  const profile = studentState?.profile;
  const competencies = studentState?.competencies ?? [];
  const errors = studentState?.recurrent_errors ?? [];
  const agenda = studentState?.spaced_repetition ?? [];
  const sessions = studentState?.recent_sessions ?? [];

  return (
    <div className="drawer-overlay" onClick={onClose}>
      <aside
        className="progress-drawer"
        onClick={(e) => e.stopPropagation()}
        aria-label="Panel de progreso académico"
      >
        <header className="drawer-header">
          <div className="drawer-title">
            <Award size={20} />
            <div>
              <h2>Mi Progreso Académico</h2>
              <span>Seguimiento longitudinal por competencias (0–4)</span>
            </div>
          </div>
          <div className="drawer-header-actions">
            <button
              type="button"
              className="icon-btn"
              onClick={onRefresh}
              disabled={isLoading}
              title="Actualizar desde STUDENT_STATE"
            >
              <RefreshCw size={16} className={isLoading ? "spin" : ""} />
            </button>
            <button
              type="button"
              className="icon-btn"
              onClick={onClose}
              title="Cerrar panel"
            >
              <X size={18} />
            </button>
          </div>
        </header>

        <div className="drawer-body">
          {/* Perfil Académico */}
          <section className="drawer-section">
            <div className="drawer-section-title">
              <UserCheck size={16} />
              <h3>Perfil Académico</h3>
            </div>

            {!profile || profile.is_template ? (
              <div className="drawer-callout">
                <p>
                  Tu perfil académico aún no ha sido registrado. Realiza el diagnóstico
                  inicial para personalizar el acompañamiento y activar tu seguimiento.
                </p>
                <button
                  type="button"
                  className="callout-action-btn"
                  onClick={() => {
                    onClose();
                    onStartDiagnostic();
                  }}
                >
                  <Sparkles size={15} />
                  <span>Iniciar diagnóstico inicial</span>
                </button>
              </div>
            ) : (
              <div className="profile-card">
                <div className="profile-grid">
                  {profile.alias && (
                    <div>
                      <span className="meta-k">Estudiante</span>
                      <strong className="meta-v">{profile.alias}</strong>
                    </div>
                  )}
                  {profile.institution_career && (
                    <div>
                      <span className="meta-k">Carrera / Institución</span>
                      <strong className="meta-v">{profile.institution_career}</strong>
                    </div>
                  )}
                  {profile.semester && (
                    <div>
                      <span className="meta-k">Ciclo / Semestre</span>
                      <strong className="meta-v">{profile.semester}</strong>
                    </div>
                  )}
                  {profile.goals && (
                    <div>
                      <span className="meta-k">Meta vigente</span>
                      <strong className="meta-v">{profile.goals}</strong>
                    </div>
                  )}
                </div>
                {profile.active_subjects.length > 0 && (
                  <div className="subject-chips">
                    {profile.active_subjects.map((sub) => (
                      <span key={sub} className="subject-chip">
                        {sub}
                      </span>
                    ))}
                  </div>
                )}
              </div>
            )}
          </section>

          {/* Matriz de Competencias 0-4 */}
          <section className="drawer-section">
            <div className="drawer-section-title">
              <BookMarked size={16} />
              <h3>Competencias Evaluadas (0–4)</h3>
            </div>

            {competencies.length === 0 ? (
              <p className="drawer-empty">Sin competencias registradas aún.</p>
            ) : (
              <div className="competency-list">
                {competencies.map((item, idx) => {
                  const meta = LEVEL_META[item.level] ?? LEVEL_META[0];
                  const pct = Math.round((item.level / 4) * 100);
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
                        <span className={`level-badge ${meta.badgeClass}`}>
                          Nivel {item.level} · {meta.label}
                        </span>
                      </div>
                      <div className="level-bar-track">
                        <div
                          className={`level-bar-fill ${meta.badgeClass}`}
                          style={{ width: `${Math.max(pct, 6)}%` }}
                        />
                      </div>
                      <div className="competency-meta">
                        <span>Estado: {item.status}</span>
                        {item.next_review && item.next_review !== "—" && (
                          <span>Próx. repaso: {item.next_review}</span>
                        )}
                      </div>
                      {item.evidence && item.evidence !== "—" && (
                        <div className="competency-evidence">
                          Evidencia: {item.evidence}
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            )}
          </section>

          {/* Errores Recurrentes E1-E5 */}
          <section className="drawer-section">
            <div className="drawer-section-title">
              <AlertCircle size={16} />
              <h3>Errores Recurrentes (E1–E5)</h3>
            </div>

            {errors.length === 0 ? (
              <div className="drawer-ok-box">
                <CheckCircle2 size={16} />
                <span>No hay patrones de error recurrentes activos.</span>
              </div>
            ) : (
              <div className="error-cards">
                {errors.map((err) => (
                  <div
                    key={err.id}
                    className={`rec-error-card ${
                      err.status.toLowerCase().includes("superado") ? "resolved" : "active"
                    }`}
                  >
                    <div className="rec-error-head">
                      <span className="code-pill">{err.code}</span>
                      <strong>{err.subject}</strong>
                      <span className="status-pill">{err.status}</span>
                    </div>
                    <p>{err.description}</p>
                    <div className="rec-error-foot">
                      <span>Frecuencia: {err.frequency}</span>
                      <span>Estrategia: {err.strategy}</span>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </section>

          {/* Repetición Espaciada */}
          <section className="drawer-section">
            <div className="drawer-section-title">
              <CalendarClock size={16} />
              <h3>Agenda de Repaso Espaciado</h3>
            </div>

            {agenda.length === 0 ? (
              <p className="drawer-empty">
                Aún no hay repasos espaciados programados. Al cerrar una sesión con
                práctica verificada se agendarán aquí.
              </p>
            ) : (
              <div className="agenda-list">
                {agenda.map((ag, i) => (
                  <div key={`${ag.topic}_${i}`} className="agenda-item">
                    <div>
                      <strong>{ag.topic}</strong>
                      <span>
                        Intervalo: {ag.interval} · Última práctica: {ag.last_practice}
                      </span>
                    </div>
                    <div className="agenda-right">
                      <span className="agenda-date">{ag.next_date}</span>
                      <span className="agenda-status">{ag.status}</span>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </section>

          {/* Bitácora Reciente */}
          <section className="drawer-section">
            <div className="drawer-section-title">
              <History size={16} />
              <h3>Bitácora de Sesiones</h3>
            </div>

            {sessions.length === 0 ? (
              <p className="drawer-empty">Sin sesiones académicas cerradas todavía.</p>
            ) : (
              <div className="history-timeline">
                {sessions
                  .slice()
                  .reverse()
                  .map((sess, idx) => (
                    <div key={`${sess.date}_${idx}`} className="history-item">
                      <div className="history-date">{sess.date}</div>
                      <strong>{sess.title}</strong>
                      {Object.entries(sess.details).length > 0 && (
                        <ul>
                          {Object.entries(sess.details).map(([k, v]) => (
                            <li key={k}>
                              <span>{k}:</span> {v}
                            </li>
                          ))}
                        </ul>
                      )}
                    </div>
                  ))}
              </div>
            )}
          </section>
        </div>
      </aside>
    </div>
  );
}
