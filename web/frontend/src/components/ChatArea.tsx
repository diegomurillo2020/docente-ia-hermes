import { useEffect, useRef, useState } from "react";
import {
  AlertTriangle,
  Award,
  Bot,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  Loader2,
  Menu,
  Send,
  Sparkles,
  Square,
  User,
  Wrench,
} from "lucide-react";
import type {
  ChatMessage,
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
  gatewayReachable: boolean;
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
  onOpenProgress: () => void;
  errorBanner: string | null;
  onDismissError: () => void;
}

const QUICK_PROMPTS = [
  {
    label: "Diagnóstico inicial",
    prompt:
      "Hola, quiero iniciar mi acompañamiento académico. Diagnostica mi nivel en mi materia actual antes de empezar.",
  },
  {
    label: "Explicar desde cero (Modo A)",
    prompt:
      "Explícame paso a paso el tema que necesito estudiar hoy, comprobando primero mis bases y cerrando con una pregunta corta.",
  },
  {
    label: "Tutoría socrática (Modo B)",
    prompt:
      "Estoy atascado en un ejercicio. Guíame con preguntas focalizadas sin darme la respuesta hecha; te comparto mi intento:",
  },
  {
    label: "Simulacro con rúbrica (Modo D)",
    prompt:
      "Prepárame un simulacro corto de 3 preguntas progresivas sin pistas hasta que entregue mis respuestas, y evalúame con rúbrica.",
  },
  {
    label: "Retomar clase anterior",
    prompt: "Retomemos la última asignatura que trabajamos y revisemos qué sigue.",
  },
  {
    label: "Cerrar sesión y guardar",
    prompt:
      "Cerremos la sesión por hoy: actualiza mi seguimiento de competencias y agenda el próximo repaso espaciado.",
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
          <Loader2 size={14} className="spin" />
        ) : (
          <CheckCircle2 size={14} className="tool-ok-icon" />
        )}
        <span>
          {running
            ? `${latest.label}…`
            : `${activities.length} paso${activities.length > 1 ? "s" : ""} docente${
                activities.length > 1 ? "s" : ""
              } verificado${activities.length > 1 ? "s" : ""}`}
        </span>
        {expanded ? <ChevronDown size={14} /> : <ChevronRight size={14} />}
      </button>

      {expanded && (
        <ul className="tool-activity-list">
          {activities.map((act) => (
            <li key={act.id} className={`tool-item tool-${act.status}`}>
              <Wrench size={12} />
              <span>
                <strong>{act.label}</strong> <code>({act.toolName})</code>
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
  gatewayReachable,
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
  onOpenProgress,
  errorBanner,
  onDismissError,
}: ChatAreaProps) {
  const [input, setInput] = useState("");
  const [careerInput, setCareerInput] = useState("");
  const [subjectInput, setSubjectInput] = useState("");
  const [goalInput, setGoalInput] = useState("");
  const endRef = useRef<HTMLDivElement | null>(null);
  const textareaRef = useRef<HTMLTextAreaElement | null>(null);

  const realCompCount = studentState?.has_real_competencies
    ? studentState.competencies.length
    : 0;
  const activeErrorCount = (studentState?.recurrent_errors ?? []).filter(
    (e) => !e.status.toLowerCase().includes("superado")
  ).length;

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
    const goal = goalInput.trim() || "dominar los fundamentos y preparar evaluaciones";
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
            <Menu size={20} />
          </button>
          <div className="selector-group">
            <label htmlFor="mode-select">Modalidad</label>
            <select
              id="mode-select"
              value={selectedMode}
              onChange={(e) => onChangeMode(e.target.value)}
            >
              <option value="AUTO">Automática (motor SAIA)</option>
              {modes.map((m) => (
                <option key={m.code} value={m.code}>
                  {m.code} · {m.name}
                </option>
              ))}
            </select>
          </div>

          <div className="selector-group">
            <label htmlFor="skill-select">Disciplina</label>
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

        <button
          type="button"
          className="header-progress-btn"
          onClick={onOpenProgress}
          title="Ver competencias, perfil y repaso espaciado"
        >
          <Award size={15} />
          <span>
            {realCompCount > 0
              ? `Competencias (${realCompCount})`
              : "Mi progreso"}
          </span>
          {activeErrorCount > 0 && (
            <span className="header-error-badge">{activeErrorCount}</span>
          )}
        </button>
      </header>

      {!gatewayReachable && (
        <div className="warning-banner">
          <AlertTriangle size={16} />
          <span>
            El servidor de Hermes no responde en este momento. Inicia la app con el
            lanzador o ejecuta <code>saia-hermes gateway run</code>.
          </span>
        </div>
      )}

      {errorBanner && (
        <div className="error-banner">
          <AlertTriangle size={16} />
          <span>{errorBanner}</span>
          <button type="button" onClick={onDismissError}>
            Cerrar
          </button>
        </div>
      )}

      <section className="chat-feed">
        {isLoadingMessages ? (
          <div className="empty-state">
            <Loader2 size={28} className="spin" />
            <p>Cargando historial de la sesión…</p>
          </div>
        ) : messages.length === 0 ? (
          <div className="empty-state">
            <div className="empty-badge">
              <Sparkles size={26} />
            </div>
            <h1>Bienvenido a SAIA-HERMES</h1>
            <p>
              Tu segundo docente universitario adaptativo en Matemáticas, Física,
              Química, Computación, Ingenierías e Investigación Científica.
            </p>

            {studentState?.profile.is_template && (
              <div className="onboarding-card">
                <div className="onboarding-head">
                  <strong>Configura tu ficha académica (Diagnóstico Nivel 0)</strong>
                  <span>
                    Opcional · Solo guarda datos académicos en <code>STUDENT_STATE/</code>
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
                    placeholder="Asignatura actual (ej. Cálculo II, Física II)"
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
                  className="onboarding-submit-btn"
                  disabled={!gatewayReachable || isStreaming}
                  onClick={handleStartOnboarding}
                >
                  <Sparkles size={15} />
                  <span>Guardar perfil e iniciar diagnóstico</span>
                </button>
              </div>
            )}

            <div className="quick-prompts-grid">
              {QUICK_PROMPTS.map((item) => (
                <button
                  key={item.label}
                  type="button"
                  className="quick-prompt-card"
                  onClick={() => handleInputResize(item.prompt)}
                >
                  <strong>{item.label}</strong>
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
                className={`message-row ${
                  msg.role === "user" ? "message-user" : "message-assistant"
                }`}
              >
                <div className="message-avatar">
                  {msg.role === "user" ? <User size={18} /> : <Bot size={18} />}
                </div>
                <div className="message-bubble">
                  <div className="message-author">
                    {msg.role === "user" ? "Estudiante" : "SAIA-HERMES"}
                  </div>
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
            placeholder="Escribe tu duda, ejercicio, código o tema de estudio… (Enter envía · Shift+Enter nueva línea)"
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
              <Square size={16} />
              <span>Detener</span>
            </button>
          ) : (
            <button
              type="button"
              className="send-btn"
              disabled={!input.trim() || !gatewayReachable}
              onClick={handleSubmit}
              title="Enviar mensaje"
            >
              <Send size={16} />
            </button>
          )}
        </div>
        <div className="composer-hint">
          SAIA-HERMES complementa al docente humano; no sustituye calificaciones oficiales ni
          resuelve exámenes en curso.
        </div>
      </footer>
    </main>
  );
}
