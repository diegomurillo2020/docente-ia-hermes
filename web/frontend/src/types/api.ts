export type WorkspaceTab = "chat" | "graph" | "profile" | "engine";

export interface SaiaStatus {
  status: string;
  profile: string;
  model: string;
  provider: string;
  raw_provider?: string;
  api_configured: boolean;
  gateway_reachable: boolean;
  available_models: string[];
  frontend_built: boolean;
}

export interface TeachingMode {
  code: string;
  name: string;
  purpose: string;
  when: string;
}

export interface SkillEntry {
  name: string;
  title: string;
  description: string;
  area: string;
  is_root: boolean;
  tags: string[];
  related_skills: string[];
  path: string;
}

export interface SkillArea {
  slug: string;
  label: string;
  root_skill: SkillEntry | null;
  skills: SkillEntry[];
}

export interface SkillsCatalog {
  total: number;
  areas: SkillArea[];
}

export interface MemoryEntryItem {
  id: string;
  index: number;
  source: "user_memory" | "agent_memory";
  text: string;
  chars: number;
}

export interface MemoryFileData {
  doc_id: "user_memory" | "agent_memory";
  path: string;
  chars_used: number;
  char_limit: number;
  entries: MemoryEntryItem[];
  raw: string;
}

export interface HermesMemories {
  user_memory: MemoryFileData;
  agent_memory: MemoryFileData;
}

export interface StudentProfile {
  alias: string;
  institution_career: string;
  semester: string;
  active_subjects: string[];
  goals: string;
  preferences: Record<string, string>;
  observations?: string[];
  raw_fields?: Record<string, string>;
  is_template: boolean;
}

export interface CompetencyItem {
  subject: string;
  competency: string;
  level: number;
  status: string;
  evidence: string;
  last_review: string;
  next_review: string;
  is_example: boolean;
}

export interface RecurrentErrorItem {
  id: string;
  detected_at: string;
  subject: string;
  code: string;
  description: string;
  frequency: number;
  strategy: string;
  status: string;
}

export interface SpacedRepetitionItem {
  topic: string;
  last_practice: string;
  interval: string;
  next_date: string;
  status: string;
}

export interface RecentSessionLog {
  date: string;
  title: string;
  details: Record<string, string>;
}

export interface StudentStateData {
  profile: StudentProfile;
  competencies: CompetencyItem[];
  has_real_competencies: boolean;
  recurrent_errors: RecurrentErrorItem[];
  immediate_goals?: string[];
  spaced_repetition: SpacedRepetitionItem[];
  recent_sessions: RecentSessionLog[];
  memories?: HermesMemories;
}

export interface ProviderOption {
  slug: string;
  label: string;
  category: "subscription" | "cloud" | "local";
  env_var: string;
  requires_api_key: boolean;
  oauth_id?: string;
  oauth_logged_in?: boolean;
  has_credentials: boolean;
  key_hint: string;
  default_base_url: string;
  models: string[];
}

export interface OAuthProviderInfo {
  id: string;
  name: string;
  flow: "device_code" | "pkce" | "external";
  docs_url: string;
  cli_command: string;
  note: string;
  status: {
    logged_in: boolean;
    source_label: string;
    token_preview: string | null;
    disconnectable: boolean;
    error?: string;
  };
}

export interface OAuthStartResponse {
  session_id: string;
  provider: string;
  flow: "device_code" | "pkce";
  auth_url?: string;
  user_code?: string;
  verification_url?: string;
  expires_in: number;
  poll_interval?: number;
}

export interface OllamaModelInfo {
  name: string;
  parameter_size: string;
  context_length: number | null;
  compatible: boolean;
  supports_tools: boolean;
}

export interface EngineState {
  active: {
    provider: string;
    display_provider: string;
    model: string;
    base_url: string;
    context_length: number | null;
  };
  providers: ProviderOption[];
  oauth_providers?: OAuthProviderInfo[];
  ollama: {
    reachable: boolean;
    models: OllamaModelInfo[];
  };
  min_context_length: number;
}

export interface VaultDocument {
  id: string;
  title: string;
  group: string;
  editable: boolean;
  char_limit: number | null;
  chars_used: number;
  description: string;
  path: string;
  content: string;
}

export interface VaultResponse {
  documents: VaultDocument[];
  memories: HermesMemories;
}

export type GraphNodeGroup =
  | "student"
  | "memory"
  | "subject"
  | "competency"
  | "error"
  | "goal"
  | "observation"
  | "skill"
  | "knowledge";

export interface GraphNode {
  id: string;
  label: string;
  group: GraphNodeGroup;
  subtitle: string;
  summary: string;
  doc_id: string | null;
  metrics: Record<string, unknown>;
}

export interface GraphEdge {
  source: string;
  target: string;
  label: string;
}

export interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
  stats: {
    total_nodes: number;
    total_edges: number;
    user_memory_chars: number;
    agent_memory_chars: number;
  };
}

export interface HermesSession {
  id: string;
  title?: string | null;
  preview?: string | null;
  source?: string | null;
  model?: string | null;
  started_at?: number | null;
  last_active?: number | null;
  message_count?: number | null;
}

export interface RawSessionMessage {
  id?: string | number;
  session_id?: string;
  role: string;
  content?: string | null;
  tool_name?: string | null;
  timestamp?: number | null;
}

export interface ToolActivity {
  id: string;
  toolName: string;
  label: string;
  status: "running" | "completed" | "failed";
  preview?: string;
}

export interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  timestamp?: number;
  activities?: ToolActivity[];
  isStreaming?: boolean;
  interrupted?: boolean;
  error?: boolean;
}

export interface PendingApproval {
  runId: string;
  command?: string;
  reason?: string;
}
