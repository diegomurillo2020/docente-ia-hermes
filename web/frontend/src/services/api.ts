import type {
  EngineState,
  GraphData,
  HermesMemories,
  HermesSession,
  OAuthProviderInfo,
  OAuthStartResponse,
  RawSessionMessage,
  SaiaStatus,
  SkillsCatalog,
  StudentStateData,
  TeachingMode,
  VaultResponse,
} from "../types/api";

async function fetchJson<T>(url: string, init?: RequestInit): Promise<T> {
  const resp = await fetch(url, init);
  const text = await resp.text();
  let data: unknown = {};
  if (text) {
    try {
      data = JSON.parse(text);
    } catch {
      data = { error: { message: text } };
    }
  }
  if (!resp.ok) {
    const errObj = data as { error?: { message?: string }; detail?: string };
    const message =
      errObj?.error?.message ||
      errObj?.detail ||
      `Error HTTP ${resp.status}`;
    throw new Error(message);
  }
  return data as T;
}

export const api = {
  getStatus: () => fetchJson<SaiaStatus>("/api/saia/status"),

  getSkills: () => fetchJson<SkillsCatalog>("/api/saia/skills"),

  getModes: () => fetchJson<{ modes: TeachingMode[] }>("/api/saia/modes"),

  getStudentState: () => fetchJson<StudentStateData>("/api/saia/student-state"),

  getEngine: (probe = true) =>
    fetchJson<EngineState>(`/api/saia/engine?probe=${probe ? "true" : "false"}`),

  switchEngine: (payload: {
    provider: string;
    model: string;
    base_url?: string;
    context_length?: number;
    api_key?: string;
    restart_gateway?: boolean;
  }) =>
    fetchJson<{
      updated: boolean;
      engine: EngineState;
      restart: { restarted: boolean; gateway_running: boolean; warning?: string };
    }>("/api/saia/engine", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }),

  getOAuthProviders: () =>
    fetchJson<{ providers: OAuthProviderInfo[] }>("/api/saia/oauth"),

  startOAuthLogin: (providerId: string) =>
    fetchJson<OAuthStartResponse>(
      `/api/saia/oauth/${encodeURIComponent(providerId)}/start`,
      { method: "POST" }
    ),

  submitOAuthCode: (providerId: string, sessionId: string, code: string) =>
    fetchJson<{ ok: boolean; status: string; message?: string }>(
      `/api/saia/oauth/${encodeURIComponent(providerId)}/submit`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: sessionId, code }),
      }
    ),

  pollOAuthSession: (providerId: string, sessionId: string) =>
    fetchJson<{ session_id: string; status: string; error_message?: string }>(
      `/api/saia/oauth/${encodeURIComponent(providerId)}/poll/${encodeURIComponent(sessionId)}`
    ),

  disconnectOAuth: (providerId: string) =>
    fetchJson<{ ok: boolean; provider: string }>(
      `/api/saia/oauth/${encodeURIComponent(providerId)}`,
      { method: "DELETE" }
    ),

  getVault: () => fetchJson<VaultResponse>("/api/saia/vault"),

  saveVaultDoc: (docId: string, content: string) =>
    fetchJson<{ saved: boolean; doc_id: string; chars_used: number; char_limit: number | null }>(
      `/api/saia/vault/${encodeURIComponent(docId)}`,
      {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ content }),
      }
    ),

  addMemoryEntry: (source: "user_memory" | "agent_memory", text: string) =>
    fetchJson<{ added: boolean; memories: HermesMemories }>("/api/saia/memory-entry", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ source, text }),
    }),

  deleteMemoryEntry: (source: "user_memory" | "agent_memory", index: number) =>
    fetchJson<{ deleted: boolean; memories: HermesMemories }>(
      `/api/saia/memory-entry/${encodeURIComponent(source)}/${index}`,
      { method: "DELETE" }
    ),

  getGraph: () => fetchJson<GraphData>("/api/saia/graph"),

  listSessions: async (): Promise<HermesSession[]> => {
    const res = await fetchJson<{ data?: HermesSession[] }>(
      "/api/sessions?limit=50&source=api_server"
    );
    return res.data ?? [];
  },

  createSession: async (title?: string): Promise<HermesSession> => {
    const res = await fetchJson<{ session: HermesSession }>("/api/sessions", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(title ? { title } : {}),
    });
    return res.session;
  },

  renameSession: async (sessionId: string, title: string): Promise<HermesSession> => {
    const res = await fetchJson<{ session: HermesSession }>(
      `/api/sessions/${encodeURIComponent(sessionId)}`,
      {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      }
    );
    return res.session;
  },

  deleteSession: async (sessionId: string): Promise<void> => {
    await fetchJson(`/api/sessions/${encodeURIComponent(sessionId)}`, {
      method: "DELETE",
    });
  },

  getSessionMessages: async (sessionId: string): Promise<RawSessionMessage[]> => {
    const res = await fetchJson<{ data?: RawSessionMessage[] }>(
      `/api/sessions/${encodeURIComponent(sessionId)}/messages`
    );
    return res.data ?? [];
  },

  approveRun: async (
    runId: string,
    choice: "once" | "session" | "always" | "deny"
  ): Promise<void> => {
    await fetchJson(`/api/runs/${encodeURIComponent(runId)}/approval`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ choice }),
    });
  },
};

export interface StreamHandlers {
  onDelta: (delta: string) => void;
  onToolEvent: (
    eventType: "tool.started" | "tool.completed" | "tool.failed" | "tool.progress",
    payload: { tool_name?: string; preview?: string }
  ) => void;
  onApprovalRequest?: (payload: {
    run_id: string;
    command?: string;
    reason?: string;
  }) => void;
  onCompleted: (content: string) => void;
  onError: (message: string) => void;
  onDone: () => void;
}

export async function streamChatMessage(
  sessionId: string,
  payload: { message: string; mode?: string; skill?: string },
  handlers: StreamHandlers,
  signal: AbortSignal
): Promise<void> {
  const resp = await fetch(
    `/api/sessions/${encodeURIComponent(sessionId)}/chat/stream`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      signal,
    }
  );

  if (!resp.ok || !resp.body) {
    const errText = await resp.text().catch(() => "");
    let message = `Error HTTP ${resp.status}`;
    try {
      const parsed = JSON.parse(errText);
      message = parsed?.error?.message || parsed?.detail || message;
    } catch {
      if (errText) message = errText;
    }
    throw new Error(message);
  }

  const reader = resp.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  let completedReceived = false;

  const processBlock = (block: string) => {
    let eventName = "message";
    const dataLines: string[] = [];

    for (const rawLine of block.split(/\r?\n/)) {
      if (!rawLine || rawLine.startsWith(":")) continue;
      if (rawLine.startsWith("event:")) {
        eventName = rawLine.slice(6).trim();
      } else if (rawLine.startsWith("data:")) {
        dataLines.push(rawLine.slice(5).trimStart());
      }
    }

    if (dataLines.length === 0) return;
    let parsed: Record<string, unknown> = {};
    try {
      parsed = JSON.parse(dataLines.join("\n"));
    } catch {
      return;
    }

    if (eventName === "assistant.delta") {
      const delta = typeof parsed.delta === "string" ? parsed.delta : "";
      if (delta) handlers.onDelta(delta);
    } else if (
      eventName === "tool.started" ||
      eventName === "tool.completed" ||
      eventName === "tool.failed" ||
      eventName === "tool.progress"
    ) {
      handlers.onToolEvent(eventName, {
        tool_name: typeof parsed.tool_name === "string" ? parsed.tool_name : undefined,
        preview: typeof parsed.preview === "string" ? parsed.preview : undefined,
      });
    } else if (eventName === "approval.request") {
      const runId = typeof parsed.run_id === "string" ? parsed.run_id : "";
      if (runId && handlers.onApprovalRequest) {
        handlers.onApprovalRequest({
          run_id: runId,
          command: typeof parsed.command === "string" ? parsed.command : undefined,
          reason: typeof parsed.reason === "string" ? parsed.reason : undefined,
        });
      }
    } else if (eventName === "assistant.completed") {
      completedReceived = true;
      const content = typeof parsed.content === "string" ? parsed.content : "";
      handlers.onCompleted(content);
    } else if (eventName === "error") {
      const message =
        typeof parsed.message === "string"
          ? parsed.message
          : "Ocurrió un error procesando la respuesta.";
      handlers.onError(message);
    } else if (eventName === "done") {
      handlers.onDone();
    }
  };

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });

    let sepIdx = buffer.indexOf("\n\n");
    while (sepIdx !== -1) {
      const block = buffer.slice(0, sepIdx);
      buffer = buffer.slice(sepIdx + 2);
      processBlock(block);
      sepIdx = buffer.indexOf("\n\n");
    }
  }

  if (buffer.trim()) {
    processBlock(buffer);
  }
  if (!completedReceived) {
    handlers.onDone();
  }
}
