export interface ProjectItem {
  title: string;
  description: string;
}

export interface ProjectsByLevel {
  beginner: ProjectItem[];
  intermediate: ProjectItem[];
  advanced: ProjectItem[];
}

export interface TechnicalSkillsByLevel {
  beginner: string[];
  intermediate: string[];
  advanced: string[];
}

export interface RoadmapPhase {
  phase: string;
  level: string;
  title: string;
  description: string;
  duration: string;
}

export interface FAQItem {
  question: string;
  answer: string;
}

export interface StudyResource {
  id: string;
  title: string;
  provider: string;
  url: string;
  cost: string;
  difficulty: string;
  duration: string;
  category: string;
  description: string;
  skills: string[];
  best_for?: string[];
}

export interface ColorPalette {
  id: string;
  name: string;
  tagline: string;
  primary: string;
  accent: string;
  secondary: string;
  bg: string;
  surface: string;
  surface_elevated: string;
}

export interface User {
  id: string;
  name: string;
  email?: string | null;
  is_guest: boolean;
  created_at?: string;
}

export interface SalaryDetails {
  range_inr: string;
  range_usd: string;
  experience_breakdown: Record<string, string>;
  disclaimer: string;
}

export interface Career {
  id: string;
  name: string;
  category: string;
  aliases: string[];
  description: string;
  responsibilities: string[];
  skills: string[];
  technical_skills: TechnicalSkillsByLevel;
  soft_skills: string[];
  tools: string[];
  education: string;
  certifications: string[];
  projects: ProjectsByLevel;
  roadmap: RoadmapPhase[];
  job_titles: string[];
  career_progression: string[];
  salary: SalaryDetails;
  market_outlook: string;
  related_careers: string[];
  faqs: FAQItem[];
}

export interface ChatMessage {
  id?: number;
  role: 'user' | 'assistant';
  content: string;
  speech_text?: string;
  intent?: string | null;
  career?: string | null;
  created_at?: string;
}

export interface ChatResponse {
  session_id: string;
  message: string;
  speech_text: string;
  intent: string;
  career?: string | null;
  related_careers: string[];
  timestamp: string;
  response?: string;
}

export interface RecommendedCareer {
  career: string;
  score: number;
  category: string;
  description: string;
  salary: string;
  why_it_fits: string[];
  matching_skills: string[];
  skills_to_develop: string[];
  recommended_starting_point: string;
  suggested_project: ProjectItem;
}

export interface RecommendationResponse {
  recommendations: RecommendedCareer[];
  user_summary: Record<string, unknown>;
}

export interface MissingSkillItem {
  skill: string;
  priority: string;
  stage: string;
}

export interface LearningPlanStep {
  step: string;
  focus: string;
  duration: string;
  goal: string;
}

export interface SkillGapResult {
  career: string;
  match_percentage: number;
  possessed_skills: string[];
  missing_skills: MissingSkillItem[];
  priority_order: string[];
  suggested_learning_plan: LearningPlanStep[];
  suggested_projects: ProjectItem[];
  estimated_timeline: string;
}

export interface ResumeResult {
  career: string;
  ats_score: number;
  summary: string;
  matched_skills: string[];
  missing_keywords: string[];
  action_verbs_recommended: string[];
  tailored_bullet_points: string[];
  resume_summary_suggestions: string[];
  improvement_tips: string[];
  ats_guidance: string;
}

export interface InterviewQuestion {
  id: string;
  category: string;
  question: string;
  sample_answer: string;
  tips: string;
}

export interface InterviewFeedback {
  score: number;
  strengths: string[];
  areas_for_improvement: string[];
  critique: string;
  sample_answer: string;
  tips: string;
}

export interface Preferences {
  interests: string[];
  current_skills: string[];
  education: string;
  preferred_career: string;
  settings: Record<string, unknown>;
}

// In local dev, Vite proxy or direct localhost:8000
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const apiBase = (import.meta as any).env?.VITE_API_BASE_URL || 'http://localhost:8000';

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const url = `${apiBase}${path}`;
  const response = await fetch(url, {
    ...init,
    headers: {
      ...(init?.body && !(init.body instanceof FormData) ? { 'Content-Type': 'application/json' } : {}),
      ...init?.headers,
    },
  });

  if (!response.ok) {
    let detail = `Request failed (${response.status})`;
    try {
      const body = await response.json();
      detail = body.detail || body.message || detail;
    } catch {
      // Keep the HTTP status when the server does not return JSON
    }
    throw new Error(detail);
  }
  return response.json() as Promise<T>;
}

export const api = {
  health: () => request<{ status: string; service: string; careers: number }>('/health'),

  careers: () => request<{ careers: Career[] }>('/api/careers'),

  careerCategories: () => request<{ categories: string[] }>('/api/careers/categories'),

  searchCareers: (q: string, category: string = '') =>
    request<{ query: string; category: string; count: number; careers: Career[] }>(
      `/api/careers/search?q=${encodeURIComponent(q)}&category=${encodeURIComponent(category)}`
    ),

  careerDetail: (nameOrId: string) => request<Career>(`/api/careers/${encodeURIComponent(nameOrId)}`),

  chat: (message: string, sessionId: string, voiceEnabled: boolean = false) =>
    request<ChatResponse>('/api/chat', {
      method: 'POST',
      body: JSON.stringify({ message, session_id: sessionId, voice_enabled: voiceEnabled }),
    }),

  history: (sessionId: string) =>
    request<{ session_id: string; messages: ChatMessage[] }>(
      `/api/sessions/${encodeURIComponent(sessionId)}/history`
    ),

  clearHistory: (sessionId: string) =>
    request<{ status: string; message: string }>(
      `/api/sessions/${encodeURIComponent(sessionId)}/history`,
      { method: 'DELETE' }
    ),

  recommendations: (payload: {
    skills: string[];
    interests: string[];
    education?: string;
    favorite_subjects?: string[];
    work_style?: string;
    career_goals?: string;
    experience_level?: string;
  }) =>
    request<RecommendationResponse>('/api/recommendations', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  skillGap: (career: string, skills: string[]) =>
    request<SkillGapResult>('/api/skill-gap', {
      method: 'POST',
      body: JSON.stringify({ career, skills }),
    }),

  resumeAnalyze: (payload: {
    career: string;
    resume_text?: string;
    education?: string;
    experience?: string;
    skills?: string[];
  }) =>
    request<ResumeResult>('/api/resume/analyze', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  resumeUpload: (file: File, career: string) => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('career', career);

    return request<{
      filename: string;
      extracted_length: number;
      text_preview: string;
      analysis: ResumeResult;
      ai_evaluation?: string;
    }>('/api/resume/upload', {
      method: 'POST',
      body: formData,
    });
  },

  interviewQuestions: (career: string) =>
    request<{ career: string; questions: InterviewQuestion[] }>(
      `/api/interview/questions/${encodeURIComponent(career)}`
    ),

  interviewFeedback: (career: string, question: string, userAnswer: string) =>
    request<InterviewFeedback>('/api/interview/feedback', {
      method: 'POST',
      body: JSON.stringify({ career, question, user_answer: userAnswer }),
    }),

  roadmap: (career: string, level: string = 'all') =>
    request<{ career: string; category?: string; level: string; roadmap: RoadmapPhase[] }>(
      `/api/roadmaps/${encodeURIComponent(career)}?level=${encodeURIComponent(level)}`
    ),

  roadmapProgress: (sessionId: string, career: string) =>
    request<{ session_id: string; career: string; completed_steps: string[] }>(
      `/api/sessions/${encodeURIComponent(sessionId)}/roadmap/${encodeURIComponent(career)}`
    ),

  saveRoadmapProgress: (sessionId: string, career: string, completedSteps: string[]) =>
    request<{ session_id: string; career: string; completed_steps: string[] }>(
      `/api/sessions/${encodeURIComponent(sessionId)}/roadmap/${encodeURIComponent(career)}`,
      {
        method: 'PUT',
        body: JSON.stringify({ completed_steps: completedSteps }),
      }
    ),

  settings: (sessionId: string) =>
    request<Record<string, unknown>>(`/api/settings/${encodeURIComponent(sessionId)}`),

  saveSettings: (sessionId: string, settings: Record<string, unknown>) =>
    request<Record<string, unknown>>(`/api/settings/${encodeURIComponent(sessionId)}`, {
      method: 'PUT',
      body: JSON.stringify(settings),
    }),

  courses: (category?: string) =>
    request<{ courses: StudyResource[] }>(
      category ? `/api/courses?category=${encodeURIComponent(category)}` : '/api/courses'
    ),

  searchCourses: (q: string) =>
    request<{ courses: StudyResource[] }>(`/api/courses/search?q=${encodeURIComponent(q)}`),

  palettes: () =>
    request<{ palettes: ColorPalette[] }>('/api/palettes'),

  voiceTranscribe: async (audioBlob: Blob): Promise<{ success: boolean; text: string; error?: string }> => {
    const formData = new FormData();
    formData.append('audio_file', audioBlob, 'recording.wav');
    return request<{ success: boolean; text: string; error?: string }>('/api/voice/transcribe', {
      method: 'POST',
      body: formData,
    });
  },

  voiceSynthesize: (text: string, rate: number = 175, engine: string = 'pyttsx3') =>
    request<{ success: boolean; audio_base64: string; format?: string; error?: string }>(
      '/api/voice/synthesize',
      {
        method: 'POST',
        body: JSON.stringify({ text, rate, engine }),
      }
    ),

  auth: {
    register: (name: string, email: string, password: string) =>
      request<{ status: string; user: User; token: string }>('/api/auth/register', {
        method: 'POST',
        body: JSON.stringify({ name, email, password }),
      }),
    login: (email: string, password: string) =>
      request<{ status: string; user: User; token: string }>('/api/auth/login', {
        method: 'POST',
        body: JSON.stringify({ email, password }),
      }),
    guest: () =>
      request<{ status: string; user: User; token: string }>('/api/auth/guest', {
        method: 'POST',
      }),
    me: (userId: string) =>
      request<{ user: User }>(`/api/auth/me?user_id=${encodeURIComponent(userId)}`),
    linkSession: (userId: string, sessionId: string) =>
      request<{ status: string }>('/api/auth/link-session', {
        method: 'POST',
        body: JSON.stringify({ user_id: userId, session_id: sessionId }),
      }),
  },
};
