import { useEffect, useRef, useState } from "react";
import {
  AlertTriangle,
  Check,
  Copy,
  Cpu,
  ExternalLink,
  HardDrive,
  Info,
  KeyRound,
  LogIn,
  LogOut,
  RefreshCw,
  Server,
  ShieldCheck,
} from "lucide-react";
import { api } from "../services/api";
import type {
  EngineState,
  OAuthProviderInfo,
  OAuthStartResponse,
  ProviderOption,
} from "../types/api";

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

  // OAuth flow state
  const [oauthFlow, setOauthFlow] = useState<OAuthStartResponse | null>(null);
  const [oauthBusy, setOauthBusy] = useState(false);
  const [pkceCodeInput, setPkceCodeInput] = useState("");
  const [codeCopied, setCodeCopied] = useState(false);
  const pollTimerRef = useRef<number | null>(null);

  const stopPolling = () => {
    if (pollTimerRef.current !== null) {
      window.clearInterval(pollTimerRef.current);
      pollTimerRef.current = null;
    }
  };

  useEffect(() => () => stopPolling(), []);

  const loadEngine = async (probe = true, keepSelection = false) => {
    setLoading(true);
    try {
      const data = await api.getEngine(probe);
      setEngineState(data);
      if (!keepSelection) {
        setSelectedProvider(data.active.display_provider || data.active.provider);
        setSelectedModel(data.active.model);
        setBaseUrl(data.active.base_url || "");
        if (data.active.context_length) {
          setContextLength(String(data.active.context_length));
        }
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
    void loadEngine(true, false);
  }, []);

  const currentProviderMeta: ProviderOption | undefined = engineState?.providers.find(
    (p) => p.slug === selectedProvider
  );

  const currentOAuthMeta: OAuthProviderInfo | undefined = engineState?.oauth_providers?.find(
    (o) => o.id === currentProviderMeta?.oauth_id
  );

  const handleSelectProvider = (slug: string) => {
    stopPolling();
    setOauthFlow(null);
    setPkceCodeInput("");
    setSelectedProvider(slug);
    setFeedback(null);
    setApiKeyInput("");
    setCustomModel("");
    const meta = engineState?.providers.find((p) => p.slug === slug);
    if (meta) {
      setBaseUrl(meta.default_base_url || "");
      setSelectedModel(meta.models[0] || "");
    }
  };

  const handleStartOAuth = async (oauthId: string) => {
    stopPolling();
    setOauthBusy(true);
    setFeedback(null);
    setPkceCodeInput("");
    try {
      const started = await api.startOAuthLogin(oauthId);
      setOauthFlow(started);

      const urlToOpen = started.verification_url || started.auth_url;
      if (urlToOpen) {
        window.open(urlToOpen, "_blank", "noopener,noreferrer");
      }

      if (started.flow === "device_code") {
        const intervalMs = Math.max(2000, (started.poll_interval ?? 3) * 1000);
        pollTimerRef.current = window.setInterval(async () => {
          try {
            const p = await api.pollOAuthSession(oauthId, started.session_id);
            if (p.status === "approved") {
              stopPolling();
              setOauthFlow(null);
              setFeedback({
                kind: "ok",
                text: `Cuenta conectada correctamente (${oauthId}). Ahora pulsa "Aplicar motor y reconectar" para activarlo.`,
              });
              await loadEngine(false, true);
            } else if (p.status === "error" || p.status === "expired") {
              stopPolling();
              setOauthFlow(null);
              setFeedback({
                kind: "err",
                text: p.error_message || "El inicio de sesión OAuth expiró o falló.",
              });
            }
          } catch {
            // Keep polling briefly until expired
          }
        }, intervalMs);
      }
    } catch (err) {
      setFeedback({
        kind: "err",
        text: err instanceof Error ? err.message : "No se pudo iniciar el flujo OAuth.",
      });
    } finally {
      setOauthBusy(false);
    }
  };

  const handleSubmitPkce = async (oauthId: string) => {
    if (!oauthFlow || !pkceCodeInput.trim()) return;
    setOauthBusy(true);
    setFeedback(null);
    try {
      const res = await api.submitOAuthCode(oauthId, oauthFlow.session_id, pkceCodeInput.trim());
      if (res.ok) {
        setOauthFlow(null);
        setPkceCodeInput("");
        setFeedback({
          kind: "ok",
          text: "Cuenta Anthropic vinculada correctamente. Pulsa 'Aplicar motor y reconectar' para usarla.",
        });
        await loadEngine(false, true);
      } else {
        setFeedback({
          kind: "err",
          text: res.message || "Código inválido o expirado.",
        });
      }
    } catch (err) {
      setFeedback({
        kind: "err",
        text: err instanceof Error ? err.message : "Error validando el código PKCE.",
      });
    } finally {
      setOauthBusy(false);
    }
  };

  const handleDisconnectOAuth = async (oauthId: string) => {
    setOauthBusy(true);
    setFeedback(null);
    try {
      await api.disconnectOAuth(oauthId);
      setFeedback({ kind: "ok", text: `Sesión OAuth desconectada (${oauthId}).` });
      await loadEngine(false, true);
    } catch (err) {
      setFeedback({
        kind: "err",
        text: err instanceof Error ? err.message : "No se pudo desconectar la cuenta.",
      });
    } finally {
      setOauthBusy(false);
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

  const subProviders = engineState?.providers.filter((p) => p.category === "subscription") ?? [];
  const cloudProviders = engineState?.providers.filter((p) => p.category === "cloud") ?? [];
  const localProviders = engineState?.providers.filter((p) => p.category === "local") ?? [];

  return (
    <div className="workspace-page">
      <header className="page-header">
        <div>
          <span className="page-eyebrow">Suscripciones OAuth · API Cloud · Ollama Local</span>
          <h1>Motores y Cuentas</h1>
          <p>
            Usa tu suscripción oficial mediante inicio de sesión OAuth (sin ingresar tu
            contraseña aquí), una API Key clásica, o modelos locales gratuitos con Ollama
            (≥ 64K contexto).
          </p>
        </div>
        <button
          type="button"
          className="btn-outline"
          onClick={() => void loadEngine(true, true)}
          disabled={loading}
        >
          <RefreshCw size={15} className={loading ? "spin" : ""} />
          <span>Actualizar estado</span>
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
            <ShieldCheck size={14} />
            <span>Planes y Cuentas OAuth</span>
          </div>
          <div className="provider-list">
            {subProviders.map((p) => (
              <button
                key={p.slug}
                type="button"
                className={`provider-card ${selectedProvider === p.slug ? "selected" : ""}`}
                onClick={() => handleSelectProvider(p.slug)}
              >
                <div className="provider-card-top">
                  <strong>{p.label}</strong>
                  <span className={`cred-pill ${p.has_credentials ? "ready" : "missing"}`}>
                    {p.has_credentials ? `Conectada ${p.key_hint}` : "Sin sesión"}
                  </span>
                </div>
                <span className="provider-models-preview">
                  {p.models.slice(0, 3).join(" · ")}
                </span>
              </button>
            ))}
          </div>

          <div className="section-label" style={{ marginTop: 18 }}>
            <Server size={14} />
            <span>Proveedores API Cloud</span>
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
            <span>Modelos Locales (Sin costo)</span>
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
          <h2>{currentProviderMeta?.label || selectedProvider}</h2>

          {/* OAuth Subscription Login Box */}
          {currentOAuthMeta && (
            <div className="oauth-box">
              <div className="oauth-box-head">
                <div>
                  <strong>Inicio de sesión oficial (OAuth)</strong>
                  <p className="muted-note" style={{ marginTop: 3 }}>
                    {currentOAuthMeta.note}
                  </p>
                </div>
                <span
                  className={`cred-pill ${
                    currentOAuthMeta.status.logged_in ? "ready" : "missing"
                  }`}
                >
                  {currentOAuthMeta.status.logged_in
                    ? `Conectada ${currentOAuthMeta.status.token_preview || ""}`
                    : "No conectada"}
                </span>
              </div>

              {currentOAuthMeta.flow === "external" ? (
                <div className="oauth-external-hint">
                  <Info size={14} />
                  <span>
                    Ejecuta en terminal: <code>{currentOAuthMeta.cli_command}</code> y luego
                    pulsa <strong>Actualizar estado</strong>.
                  </span>
                </div>
              ) : currentOAuthMeta.status.logged_in ? (
                <div className="oauth-actions-row">
                  <span className="muted-note">
                    Origen: <code>{currentOAuthMeta.status.source_label}</code>
                  </span>
                  {currentOAuthMeta.status.disconnectable && (
                    <button
                      type="button"
                      className="btn-outline"
                      disabled={oauthBusy}
                      onClick={() => void handleDisconnectOAuth(currentOAuthMeta.id)}
                    >
                      <LogOut size={14} />
                      <span>Desconectar cuenta</span>
                    </button>
                  )}
                </div>
              ) : (
                <div className="oauth-actions-col">
                  <button
                    type="button"
                    className="btn-primary-solid"
                    disabled={oauthBusy}
                    onClick={() => void handleStartOAuth(currentOAuthMeta.id)}
                  >
                    <LogIn size={15} />
                    <span>
                      {oauthBusy
                        ? "Iniciando conexión…"
                        : "Conectar cuenta en página oficial"}
                    </span>
                  </button>

                  {oauthFlow && oauthFlow.provider === currentOAuthMeta.id && (
                    <div className="oauth-pending-card">
                      {oauthFlow.flow === "device_code" && oauthFlow.user_code && (
                        <>
                          <p>
                            1. Se abrió la página oficial de verificación. Si no se abrió,
                            haz clic aquí:
                          </p>
                          <a
                            href={oauthFlow.verification_url}
                            target="_blank"
                            rel="noreferrer"
                            className="oauth-link"
                          >
                            <span>{oauthFlow.verification_url}</span>
                            <ExternalLink size={13} />
                          </a>
                          <p style={{ marginTop: 8 }}>
                            2. Ingresa este código de dispositivo y aprueba el acceso:
                          </p>
                          <div className="device-code-row">
                            <code className="device-code-badge">{oauthFlow.user_code}</code>
                            <button
                              type="button"
                              className="btn-outline"
                              onClick={() => {
                                void navigator.clipboard.writeText(oauthFlow.user_code || "");
                                setCodeCopied(true);
                                setTimeout(() => setCodeCopied(false), 1500);
                              }}
                            >
                              {codeCopied ? <Check size={14} /> : <Copy size={14} />}
                              <span>{codeCopied ? "Copiado" : "Copiar"}</span>
                            </button>
                          </div>
                          <span className="muted-note">
                            Esperando confirmación automática…
                          </span>
                        </>
                      )}

                      {oauthFlow.flow === "pkce" && oauthFlow.auth_url && (
                        <>
                          <p>
                            1. Autoriza en Anthropic en la pestaña que se abrió (o{" "}
                            <a
                              href={oauthFlow.auth_url}
                              target="_blank"
                              rel="noreferrer"
                              className="oauth-link"
                            >
                              abre el enlace aquí
                            </a>
                            ).
                          </p>
                          <p>2. Pega abajo el código completo (formato <code>code#state</code>):</p>
                          <div className="pkce-submit-row">
                            <input
                              type="text"
                              placeholder="Pega aquí code#state"
                              value={pkceCodeInput}
                              onChange={(e) => setPkceCodeInput(e.target.value)}
                            />
                            <button
                              type="button"
                              className="btn-primary-solid"
                              disabled={oauthBusy || !pkceCodeInput.trim()}
                              onClick={() => void handleSubmitPkce(currentOAuthMeta.id)}
                            >
                              Confirmar código
                            </button>
                          </div>
                        </>
                      )}
                    </div>
                  )}
                </div>
              )}
            </div>
          )}

          {selectedProvider === "deepseek" && (
            <div className="oauth-external-hint">
              <Info size={15} />
              <span>
                DeepSeek no ofrece OAuth para usar su chat web sin API key desde agentes
                externos. Requiere <code>DEEPSEEK_API_KEY</code> (o usar modelos gratuitos
                locales vía <strong>Ollama</strong>).
              </span>
            </div>
          )}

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
              placeholder="Ej. gpt-5.4, claude-sonnet-4-6, deepseek-chat, saia-llama8b"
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
                  : "(opcional si ya iniciaste sesión OAuth)"}
              </label>
              <input
                id="engine-api-key"
                type="password"
                autoComplete="off"
                placeholder={
                  currentProviderMeta.has_credentials
                    ? "Dejar vacío para mantener la credencial actual"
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
              Se guarda en el perfil aislado <code>saia-hermes</code>.
            </span>
          </div>
        </section>
      </div>
    </div>
  );
}
