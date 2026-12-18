export interface SaiaStatus {
  status: string;
  profile: string;
  model: string;
  provider: string;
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

export interface StudentProfile {
  alias: string;
  institution_career: string;
  semester: string;
  active_subjects: string[];
  goals: string;
  preferences: Record<string, string>;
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
  spaced_repetition: SpacedRepetitionItem[];
  recent_sessions: RecentSessionLog[];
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
