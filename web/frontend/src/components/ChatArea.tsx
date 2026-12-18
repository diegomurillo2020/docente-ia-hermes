import { useEffect, useRef, useState } from "react";
import {
  AlertTriangle,
  ArrowRight,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  Cpu,
  Loader2,
  Menu,
  Network,
  Send,
  Square,
  Wrench,
} from "lucide-react";
import type {
  ChatMessage,
  SaiaStatus,
  SkillsCatalog,
  StudentStateData,
  TeachingMode,
  ToolActivity,
} from "../types/api";
import { MarkdownMessage } from "./MarkdownMessage";

interface ChatAreaProps {
  messages: ChatMessage[];
  isLoadingMessages: boolean;
  isStreaming: boolean;
  status: SaiaStatus | null;
  modes: TeachingMode[];
  skillsCatalog: SkillsCatalog | null;
  studentState: StudentStateData | null;
  selectedMode: string;
  selectedSkill: string;
  onChangeMode: (mode: string) => void;
  onChangeSkill: (skill: string) => void;
  onSendMessage: (text: string) => void;
  onStopStreaming: () => void;
  onOpenSidebar: () => void;
  onOpenEngine: () => void;
  onOpenGraph: () => void;
  errorBanner: string | null;
  onDismissError: () => void;
}

const STUDY_STARTERS = [
  {
    title: "Retomar estudio y nivelación",
    prompt: "Retomemos mi plan actual y empecemos con la siguiente meta de aprendizaje.",
  },
  {
    title: "Explicación paso a paso (Modo A)",
    prompt:
      "Explícame el fundamento del tema que voy a estudiar hoy, verificando mis bases antes de avanzar.",
  },
  {
    title: "Tutoría guiada por preguntas (Modo B)",
    prompt:
      "Tengo este intento de solución y me trabé en un paso. Guíame sin darme la respuesta hecha:",
  },
  {
    title: "Simulacro con rúbrica (Modo D)",
    prompt:
      "Hazme un simulacro corto de 3 preguntas progresivas sin pistas hasta que responda, y califícalo con rúbrica.",
  },
];

function ToolActivitiesPill({ activities }: { activities: ToolActivity[] }) {
  const [expanded, setExpanded] = useState(false);
  if (!activities.length) return null;

  const running = activities.some((a) => a.status === "running");
  const latest = activities[activities.length - 1];

  return (
    <div className="tool-activity-box">
      <button
        type="button"
        className="tool-activity-toggle"
        onClick={() => setExpanded((prev) => !prev)}
      >
        {running ? (
          <Loader2 size={13} className="spin" />
        ) : (
          <CheckCircle2 size={13} className="tool-ok-icon" />
        )}
        <span>
          {running
            ? `${latest.label}…`
            : `${activities.length} consulta${activities.length > 1 ? "s" : ""} al núcleo docente`}
        </span>
        {expanded ? <ChevronDown size={13} /> : <ChevronRight size={13} />}
      </button>

      {expanded && (
        <ul className="tool-activity-list">
          {activities.map((act) => (
            <li key={act.id} className={`tool-item tool-${act.status}`}>
              <Wrench size={11} />
              <span>
                <strong>{act.label}</strong> <code>{act.toolName}</code>
                {act.preview ? ` — ${act.preview}` : ""}
              </span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export function ChatArea({
  messages,
  isLoadingMessages,
  isStreaming,
  status,
  modes,
  skillsCatalog,
  studentState,
  selectedMode,
  selectedSkill,
  onChangeMode,
  onChangeSkill,
  onSendMessage,
  onStopStreaming,
  onOpenSidebar,
  onOpenEngine,
  onOpenGraph,
  errorBanner,
  onDismissError,
}: ChatAreaProps) {
  const [input, setInput] = useState("");
  const [careerInput, setCareerInput] = useState("");
  const [subjectInput, setSubjectInput] = useState("");
  const [goalInput, setGoalInput] = useState("");
  const endRef = useRef<HTMLDivElement | null>(null);
  const textareaRef = useRef<HTMLTextAreaElement | null>(null);

  const gatewayReachable = status?.gateway_reachable ?? true;
  const profile = studentState?.profile;
  const immediateGoals = studentState?.immediate_goals ?? [];

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isStreaming]);

  const handleSubmit = () => {
    const trimmed = input.trim();
    if (!trimmed || isStreaming) return;
    setInput("");
    if (textareaRef.current) {
      textareaRef.current.style.height = "auto";
    }
    onSendMessage(trimmed);
  };

  const handleInputResize = (val: string) => {
    setInput(val);
    if (textareaRef.current) {
      textareaRef.current.style.height = "auto";
      textareaRef.current.style.height = `${Math.min(textareaRef.current.scrollHeight, 180)}px`;
    }
  };

  const handleStartOnboarding = () => {
    if (isStreaming || !gatewayReachable) return;
    const career = careerInput.trim() || "Carrera universitaria";
    const subject = subjectInput.trim() || "mi asignatura principal";
    const goal = goalInput.trim() || "dominar los fundamentos";
    onSendMessage(
      `Hola SAIA-HERMES. Estudio ${career}; actualmente curso ${subject} y mi meta es ${goal}. Registra mi perfil académico y hazme el diagnóstico inicial de Nivel 0.`
    );
  };

  return (
    <main className="chat-main">
      <header className="chat-header">
        <div className="chat-header-left">
          <button
            type="button"
            className="mobile-menu-btn"
            onClick={onOpenSidebar}
            title="Abrir menú"
          >
            <Menu size={18} />
          </button>

          <div className="selector-group">
            <label htmlFor="mode-select">Modalidad</label>
            <select
              id="mode-select"
              value={selectedMode}
              onChange={(e) => onChangeMode(e.target.value)}
            >
              <option value="AUTO">Automática</option>
              {modes.map((m) => (
                <option key={m.code} value={m.code}>
                  {m.code} · {m.name}
                </option>
              ))}
            </select>
          </div>

          <div className="selector-group">
            <label htmlFor="skill-select">Materia</label>
            <select
              id="skill-select"
              value={selectedSkill}
              onChange={(e) => onChangeSkill(e.target.value)}
            >
              <option value="">Detección automática</option>
              {skillsCatalog?.areas.map((area) => (
                <optgroup key={area.slug} label={area.label}>
                  {area.root_skill && (
                    <option value={area.root_skill.name}>
                      {area.label} (General)
                    </option>
                  )}
                  {area.skills.map((sk) => (
                    <option key={sk.name} value={sk.name}>
                      {sk.name}
                    </option>
                  ))}
                </optgroup>
              ))}
            </select>
          </div>
        </div>

        <div className="chat-header-right">
          <button
            type="button"
            className="header-pill-btn"
            onClick={onOpenGraph}
            title="Ver grafo de memoria estilo Obsidian"
          >
            <Network size={14} />
            <span>Grafo</span>
          </button>
          <button
            type="button"
            className="header-pill-btn"
            onClick={onOpenEngine}
            title="Cambiar proveedor o modelo (Cloud u Ollama)"
          >
            <Cpu size={14} />
            <span>{status ? `${status.provider} · ${status.model}` : "Motor"}</span>
          </button>
        </div>
      </header>

      {!gatewayReachable && (
        <div className="warning-banner">
          <AlertTriangle size={15} />
          <span>
            El motor Hermes no responde. Inícialo con <code>saia-hermes-web</code> o{" "}
            <code>saia-hermes gateway run</code>.
          </span>
        </div>
      )}

      {errorBanner && (
        <div className="error-banner">
          <AlertTriangle size={15} />
          <span>{errorBanner}</span>
          <button type="button" onClick={onDismissError}>
            Cerrar
          </button>
        </div>
      )}

      <section className="chat-feed">
        {isLoadingMessages ? (
          <div className="empty-state">
            <Loader2 size={24} className="spin" />
            <p>Cargando cuaderno de sesión…</p>
          </div>
        ) : messages.length === 0 ? (
          <div className="empty-notebook">
            <div className="empty-notebook-head">
              <span className="page-eyebrow">Sesión de Estudio</span>
              <h1>Cuaderno Docente SAIA-HERMES</h1>
              <p>
                Acompañamiento universitario basado en diagnóstico, tutoría socrática,
                práctica verificada y seguimiento longitudinal.
              </p>
            </div>

            {profile && !profile.is_template ? (
              <div className="student-context-strip">
                <div>
                  <strong>
                    {profile.alias || profile.institution_career || "Estudiante registrado"}
                  </strong>
                  <span>
                    {profile.active_subjects.length > 0
                      ? profile.active_subjects.join(" · ")
                      : "Sin materias activas"}
                    {immediateGoals[0] ? ` — Próximo paso: ${immediateGoals[0]}` : ""}
                  </span>
                </div>
                {immediateGoals[0] && (
                  <button
                    type="button"
                    className="btn-outline"
                    disabled={!gatewayReachable || isStreaming}
                    onClick={() =>
                      onSendMessage(
                        `Retomemos mi plan de estudio con la meta actual: ${immediateGoals[0]}`
                      )
                    }
                  >
                    <span>Continuar</span>
                    <ArrowRight size={14} />
                  </button>
                )}
              </div>
            ) : (
              <div className="onboarding-card">
                <div className="onboarding-head">
                  <strong>Registro académico inicial (Nivel 0)</strong>
                  <span>
                    Solo guarda datos de estudio en <code>STUDENT_STATE/</code> y{" "}
                    <code>USER.md</code>.
                  </span>
                </div>
                <div className="onboarding-fields">
                  <input
                    type="text"
                    placeholder="Carrera y semestre (ej. Ing. Sistemas, 3.er sem)"
                    value={careerInput}
                    onChange={(e) => setCareerInput(e.target.value)}
                  />
                  <input
                    type="text"
                    placeholder="Asignatura actual (ej. Física I, Cálculo II)"
                    value={subjectInput}
                    onChange={(e) => setSubjectInput(e.target.value)}
                  />
                  <input
                    type="text"
                    placeholder="Meta (ej. preparar primer parcial)"
                    value={goalInput}
                    onChange={(e) => setGoalInput(e.target.value)}
                  />
                </div>
                <button
                  type="button"
                  className="btn-primary-solid"
                  disabled={!gatewayReachable || isStreaming}
                  onClick={handleStartOnboarding}
                >
                  <span>Registrar ficha e iniciar diagnóstico</span>
                </button>
              </div>
            )}

            <div className="starters-list">
              {STUDY_STARTERS.map((item) => (
                <button
                  key={item.title}
                  type="button"
                  className="starter-row"
                  onClick={() => handleInputResize(item.prompt)}
                >
                  <strong>{item.title}</strong>
                  <span>{item.prompt}</span>
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="messages-container">
            {messages.map((msg) => (
              <article
                key={msg.id}
                className={`notebook-entry ${
                  msg.role === "user" ? "entry-student" : "entry-docent"
                }`}
              >
                <div className="entry-meta">
                  <span className="entry-role">
                    {msg.role === "user" ? "Estudiante" : "SAIA-HERMES"}
                  </span>
                </div>
                <div className="entry-body">
                  {msg.activities && msg.activities.length > 0 && (
                    <ToolActivitiesPill activities={msg.activities} />
                  )}
                  {msg.content ? (
                    <MarkdownMessage content={msg.content} />
                  ) : msg.isStreaming ? (
                    <div className="typing-indicator">
                      <span />
                      <span />
                      <span />
                    </div>
                  ) : null}
                  {msg.interrupted && (
                    <div className="message-note">Respuesta detenida por el estudiante.</div>
                  )}
                </div>
              </article>
            ))}
            <div ref={endRef} />
          </div>
        )}
      </section>

      <footer className="chat-composer-wrap">
        <div className="chat-composer">
          <textarea
            ref={textareaRef}
            rows={1}
            placeholder="Escribe tu duda, desarrollo paso a paso, código o tema de estudio… (Enter envía · Shift+Enter nueva línea)"
            value={input}
            onChange={(e) => handleInputResize(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                handleSubmit();
              }
            }}
          />
          {isStreaming ? (
            <button
              type="button"
              className="send-btn stop-btn"
              onClick={onStopStreaming}
              title="Detener respuesta"
            >
              <Square size={14} />
              <span>Detener</span>
            </button>
          ) : (
            <button
              type="button"
              className="send-btn"
              disabled={!input.trim() || !gatewayReachable}
              onClick={handleSubmit}
              title="Enviar"
            >
              <Send size={15} />
            </button>
          )}
        </div>
        <div className="composer-hint">
          Acompañamiento docente complementario · No emite calificaciones oficiales ni
          resuelve exámenes en curso.
        </div>
      </footer>
    </main>
  );
}
