import { useEffect, useState } from "react";
import {
  AlertTriangle,
  Check,
  Cpu,
  HardDrive,
  KeyRound,
  RefreshCw,
  Server,
} from "lucide-react";
import { api } from "../services/api";
import type { EngineState, ProviderOption } from "../types/api";

interface EnginePanelProps {
  onEngineUpdated: () => void;
}

export function EnginePanel({ onEngineUpdated }: EnginePanelProps) {
  const [engineState, setEngineState] = useState<EngineState | null>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [feedback, setFeedback] = useState<{ kind: "ok" | "err" | "warn"; text: string } | null>(
    null
  );

  const [selectedProvider, setSelectedProvider] = useState("kimi-coding");
  const [selectedModel, setSelectedModel] = useState("kimi-k2.6");
  const [customModel, setCustomModel] = useState("");
  const [baseUrl, setBaseUrl] = useState("");
  const [contextLength, setContextLength] = useState("65536");
  const [apiKeyInput, setApiKeyInput] = useState("");

  const loadEngine = async (probe = true) => {
    setLoading(true);
    try {
      const data = await api.getEngine(probe);
      setEngineState(data);
      setSelectedProvider(data.active.display_provider || data.active.provider);
      setSelectedModel(data.active.model);
      setBaseUrl(data.active.base_url || "");
      if (data.active.context_length) {
        setContextLength(String(data.active.context_length));
      }
    } catch (err) {
      setFeedback({
        kind: "err",
        text: err instanceof Error ? err.message : "No se pudo consultar la configuración de motores.",
      });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void loadEngine(true);
  }, []);

  const currentProviderMeta: ProviderOption | undefined = engineState?.providers.find(
    (p) => p.slug === selectedProvider
  );

  const handleSelectProvider = (slug: string) => {
    setSelectedProvider(slug);
    setFeedback(null);
    setApiKeyInput("");
    setCustomModel("");
    const meta = engineState?.providers.find((p) => p.slug === slug);
    if (meta) {
      setBaseUrl(meta.default_base_url || "");
      if (meta.models.length > 0) {
        setSelectedModel(meta.models[0]);
      } else {
        setSelectedModel("");
      }
    }
  };

  const handleApplyEngine = async () => {
    const finalModel = (customModel.trim() || selectedModel).trim();
    if (!finalModel) {
      setFeedback({ kind: "err", text: "Indica o selecciona un modelo válido." });
      return;
    }
    setSaving(true);
    setFeedback(null);
    try {
      const isLocal = selectedProvider === "ollama" || selectedProvider === "custom";
      const parsedCtx = parseInt(contextLength, 10);
      const res = await api.switchEngine({
        provider: selectedProvider,
        model: finalModel,
        base_url: baseUrl.trim() || undefined,
        context_length: isLocal && !Number.isNaN(parsedCtx) ? parsedCtx : undefined,
        api_key: apiKeyInput.trim() || undefined,
        restart_gateway: true,
      });
      setEngineState(res.engine);
      setApiKeyInput("");
      setCustomModel("");
      onEngineUpdated();
      if (res.restart.warning) {
        setFeedback({ kind: "warn", text: res.restart.warning });
      } else if (res.restart.restarted) {
        setFeedback({
          kind: "ok",
          text: `Motor cambiado a ${finalModel} y gateway reconectado.`,
        });
      } else {
        setFeedback({
          kind: "ok",
          text: `Motor guardado (${finalModel}). Se usará al iniciar el gateway.`,
        });
      }
    } catch (err) {
      setFeedback({
        kind: "err",
        text: err instanceof Error ? err.message : "No se pudo cambiar el motor.",
      });
    } finally {
      setSaving(false);
    }
  };

  const cloudProviders = engineState?.providers.filter((p) => p.category === "cloud") ?? [];
  const localProviders = engineState?.providers.filter((p) => p.category === "local") ?? [];

  return (
    <div className="workspace-page">
      <header className="page-header">
        <div>
          <span className="page-eyebrow">Configuración de Inferencia</span>
          <h1>Motores y Modelos de Lenguaje</h1>
          <p>
            Cambia entre proveedores en la nube o modelos locales con Ollama sin salir de
            la aplicación. Hermes exige una ventana mínima de 64,000 tokens.
          </p>
        </div>
        <button
          type="button"
          className="btn-outline"
          onClick={() => void loadEngine(true)}
          disabled={loading}
        >
          <RefreshCw size={15} className={loading ? "spin" : ""} />
          <span>Detectar modelos locales</span>
        </button>
      </header>

      {engineState && (
        <div className="active-engine-banner">
          <div className="active-engine-info">
            <Cpu size={18} />
            <div>
              <span className="meta-k">Motor activo actualmente</span>
              <strong>
                {engineState.active.display_provider} · {engineState.active.model}
              </strong>
            </div>
          </div>
          {engineState.active.base_url && (
            <code className="endpoint-chip">{engineState.active.base_url}</code>
          )}
        </div>
      )}

      {feedback && (
        <div className={`feedback-bar feedback-${feedback.kind}`}>
          {feedback.kind === "ok" ? <Check size={16} /> : <AlertTriangle size={16} />}
          <span>{feedback.text}</span>
        </div>
      )}

      <div className="engine-grid">
        <section className="engine-column">
          <div className="section-label">
            <Server size={14} />
            <span>Proveedores Cloud</span>
          </div>
          <div className="provider-list">
            {cloudProviders.map((p) => (
              <button
                key={p.slug}
                type="button"
                className={`provider-card ${selectedProvider === p.slug ? "selected" : ""}`}
                onClick={() => handleSelectProvider(p.slug)}
              >
                <div className="provider-card-top">
                  <strong>{p.label}</strong>
                  <span className={`cred-pill ${p.has_credentials ? "ready" : "missing"}`}>
                    {p.has_credentials ? `Lista ${p.key_hint}` : "Sin clave"}
                  </span>
                </div>
                <span className="provider-models-preview">
                  {p.models.slice(0, 3).join(" · ")}
                </span>
              </button>
            ))}
          </div>

          <div className="section-label" style={{ marginTop: 18 }}>
            <HardDrive size={14} />
            <span>Modelos Locales / Offline</span>
          </div>
          <div className="provider-list">
            {localProviders.map((p) => (
              <button
                key={p.slug}
                type="button"
                className={`provider-card ${selectedProvider === p.slug ? "selected" : ""}`}
                onClick={() => handleSelectProvider(p.slug)}
              >
                <div className="provider-card-top">
                  <strong>{p.label}</strong>
                  <span className="cred-pill ready">
                    {p.slug === "ollama"
                      ? engineState?.ollama.reachable
                        ? "Ollama activo"
                        : "Ollama apagado"
                      : "Local / LAN"}
                  </span>
                </div>
                <span className="provider-models-preview">
                  {p.default_base_url}
                </span>
              </button>
            ))}
          </div>
        </section>

        <section className="engine-config-panel">
          <h2>
            Configurar {currentProviderMeta?.label || selectedProvider}
          </h2>

          {selectedProvider === "ollama" && engineState?.ollama && (
            <div className="ollama-box">
              <div className="ollama-box-head">
                <strong>
                  {engineState.ollama.reachable
                    ? `Modelos instalados en Ollama (${engineState.ollama.models.length})`
                    : "Ollama no detectado en 127.0.0.1:11434"}
                </strong>
                <span>Mínimo requerido: 64K</span>
              </div>
              {engineState.ollama.reachable ? (
                <div className="ollama-models-grid">
                  {engineState.ollama.models.map((m) => (
                    <button
                      key={m.name}
                      type="button"
                      disabled={!m.compatible}
                      className={`ollama-chip ${
                        selectedModel === m.name && !customModel ? "active" : ""
                      } ${!m.compatible ? "incompatible" : ""}`}
                      onClick={() => {
                        setSelectedModel(m.name);
                        setCustomModel("");
                        if (m.context_length) {
                          setContextLength(String(Math.min(m.context_length, 131072)));
                        }
                      }}
                      title={
                        m.compatible
                          ? `Contexto: ${m.context_length ?? "desconocido"}`
                          : `Contexto ${m.context_length} < 64K (rechazado por Hermes)`
                      }
                    >
                      <span>{m.name}</span>
                      <small>
                        {m.parameter_size ? `${m.parameter_size} · ` : ""}
                        {m.context_length ? `${Math.round(m.context_length / 1024)}K` : "64K+"}
                        {!m.compatible ? " (<64K)" : ""}
                      </small>
                    </button>
                  ))}
                </div>
              ) : (
                <p className="muted-note">
                  Inicia Ollama con <code>ollama serve</code> para detectar tus modelos
                  locales automáticamente.
                </p>
              )}
            </div>
          )}

          <div className="form-field">
            <label htmlFor="engine-model-select">Modelo recomendado / disponible</label>
            <select
              id="engine-model-select"
              value={selectedModel}
              onChange={(e) => {
                setSelectedModel(e.target.value);
                setCustomModel("");
              }}
            >
              {(currentProviderMeta?.models ?? []).map((m) => (
                <option key={m} value={m}>
                  {m}
                </option>
              ))}
              {selectedModel &&
                !(currentProviderMeta?.models ?? []).includes(selectedModel) && (
                  <option value={selectedModel}>{selectedModel}</option>
                )}
            </select>
          </div>

          <div className="form-field">
            <label htmlFor="engine-custom-model">
              O escribe el ID exacto de otro modelo (opcional)
            </label>
            <input
              id="engine-custom-model"
              type="text"
              placeholder="Ej. deepseek-reasoner, claude-sonnet-4-6, saia-llama8b"
              value={customModel}
              onChange={(e) => setCustomModel(e.target.value)}
            />
          </div>

          {currentProviderMeta?.requires_api_key && (
            <div className="form-field">
              <label htmlFor="engine-api-key">
                <KeyRound size={13} style={{ verticalAlign: "middle", marginRight: 5 }} />
                {currentProviderMeta.env_var}{" "}
                {currentProviderMeta.has_credentials
                  ? `(actual ${currentProviderMeta.key_hint} — deja vacío para conservarla)`
                  : "(requerida)"}
              </label>
              <input
                id="engine-api-key"
                type="password"
                autoComplete="off"
                placeholder={
                  currentProviderMeta.has_credentials
                    ? "Dejar vacío para mantener la clave guardada"
                    : `Pega tu ${currentProviderMeta.env_var}`
                }
                value={apiKeyInput}
                onChange={(e) => setApiKeyInput(e.target.value)}
              />
            </div>
          )}

          {(selectedProvider === "ollama" || selectedProvider === "custom") && (
            <div className="form-row-2">
              <div className="form-field">
                <label htmlFor="engine-base-url">URL Base (OpenAI compatible)</label>
                <input
                  id="engine-base-url"
                  type="text"
                  value={baseUrl}
                  onChange={(e) => setBaseUrl(e.target.value)}
                />
              </div>
              <div className="form-field">
                <label htmlFor="engine-ctx">Ventana de contexto (≥ 64000)</label>
                <input
                  id="engine-ctx"
                  type="number"
                  min={64000}
                  step={1024}
                  value={contextLength}
                  onChange={(e) => setContextLength(e.target.value)}
                />
              </div>
            </div>
          )}

          <div className="engine-actions">
            <button
              type="button"
              className="btn-primary-solid"
              disabled={saving}
              onClick={() => void handleApplyEngine()}
            >
              {saving ? "Aplicando y reconectando…" : "Aplicar motor y reconectar"}
            </button>
            <span className="muted-note">
              Se guarda en el perfil aislado <code>saia-hermes</code> sin tocar otras
              configuraciones personales.
            </span>
          </div>
        </section>
      </div>
    </div>
  );
}
