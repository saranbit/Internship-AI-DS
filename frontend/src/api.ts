import {
  FALLBACK_PALETTES,
  loadCachedCareers,
  loadCachedCourses,
  loadCachedInterviewQuestions,
  getOfflineRoadmap,
  getOfflineRecommendations,
  getOfflineSkillGap,
  generateOfflineResumeAnalysis,
  generateOfflineChatResponse,
  getOfflineUser,
} from './offlineFallback';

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

// Smart origin detection: Use custom backend if specified; otherwise localhost in dev or cloud-offline in prod
const isCloudOrigin =
  typeof window !== 'undefined' &&
  window.location.hostname !== 'localhost' &&
  window.location.hostname !== '127.0.0.1';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
const customApiBase = (import.meta as any).env?.VITE_API_BASE_URL;
const apiBase = customApiBase || (isCloudOrigin ? '' : 'http://localhost:8000');

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  if (!apiBase) {
    throw new Error('Cloud origin without dedicated backend');
  }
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
  health: async () => {
    try {
      return await request<{ status: string; service: string; careers: number }>('/health');
    } catch {
      const careers = await loadCachedCareers();
      return { status: 'ok', service: 'CareerVoice AI Cloud Engine', careers: careers.length || 46 };
    }
  },

  careers: async () => {
    try {
      return await request<{ careers: Career[] }>('/api/careers');
    } catch {
      const list = await loadCachedCareers();
      return { careers: list };
    }
  },

  careerCategories: async () => {
    try {
      return await request<{ categories: string[] }>('/api/careers/categories');
    } catch {
      const list = await loadCachedCareers();
      const cats = Array.from(new Set(list.map((c) => c.category))).filter(Boolean);
      return {
        categories:
          cats.length > 0
            ? cats
            : ['Technology', 'Healthcare', 'Engineering', 'Aviation', 'Defense', 'Business & Commerce', 'Law & Legal'],
      };
    }
  },

  searchCareers: async (q: string, category: string = '') => {
    try {
      return await request<{ query: string; category: string; count: number; careers: Career[] }>(
        `/api/careers/search?q=${encodeURIComponent(q)}&category=${encodeURIComponent(category)}`
      );
    } catch {
      const list = await loadCachedCareers();
      const query = q.toLowerCase().trim();
      const cat = category.toLowerCase().trim();
      const filtered = list.filter((c) => {
        const matchesCat = !cat || c.category.toLowerCase().includes(cat);
        const matchesQ =
          !query ||
          c.name.toLowerCase().includes(query) ||
          c.description.toLowerCase().includes(query) ||
          c.skills.some((s) => s.toLowerCase().includes(query)) ||
          c.aliases?.some((a) => a.toLowerCase().includes(query));
        return matchesCat && matchesQ;
      });
      return { query: q, category, count: filtered.length, careers: filtered };
    }
  },

  careerDetail: async (nameOrId: string) => {
    try {
      return await request<Career>(`/api/careers/${encodeURIComponent(nameOrId)}`);
    } catch {
      const list = await loadCachedCareers();
      const target = nameOrId.toLowerCase().trim();
      const found = list.find(
        (c) =>
          c.id.toLowerCase() === target ||
          c.name.toLowerCase() === target ||
          c.aliases?.some((a) => a.toLowerCase() === target)
      );
      if (found) return found;
      throw new Error(`Career "${nameOrId}" not found`);
    }
  },

  chat: async (message: string, sessionId: string, voiceEnabled: boolean = false) => {
    try {
      return await request<ChatResponse>('/api/chat', {
        method: 'POST',
        body: JSON.stringify({ message, session_id: sessionId, voice_enabled: voiceEnabled }),
      });
    } catch {
      return await generateOfflineChatResponse(message, sessionId);
    }
  },

  history: async (sessionId: string) => {
    try {
      return await request<{ session_id: string; messages: ChatMessage[] }>(
        `/api/sessions/${encodeURIComponent(sessionId)}/history`
      );
    } catch {
      const raw = localStorage.getItem(`careervoice_history_${sessionId}`);
      const messages: ChatMessage[] = raw ? JSON.parse(raw) : [];
      return { session_id: sessionId, messages };
    }
  },

  clearHistory: async (sessionId: string) => {
    try {
      return await request<{ status: string; message: string }>(
        `/api/sessions/${encodeURIComponent(sessionId)}/history`,
        { method: 'DELETE' }
      );
    } catch {
      localStorage.removeItem(`careervoice_history_${sessionId}`);
      return { status: 'success', message: 'History cleared' };
    }
  },

  recommendations: async (payload: {
    skills: string[];
    interests: string[];
    education?: string;
    favorite_subjects?: string[];
    work_style?: string;
    career_goals?: string;
    experience_level?: string;
  }) => {
    try {
      return await request<RecommendationResponse>('/api/recommendations', {
        method: 'POST',
        body: JSON.stringify(payload),
      });
    } catch {
      return await getOfflineRecommendations(payload.skills, payload.interests, payload.education);
    }
  },

  skillGap: async (career: string, skills: string[]) => {
    try {
      return await request<SkillGapResult>('/api/skill-gap', {
        method: 'POST',
        body: JSON.stringify({ career, skills }),
      });
    } catch {
      return await getOfflineSkillGap(career, skills);
    }
  },

  resumeAnalyze: async (payload: {
    career: string;
    resume_text?: string;
    education?: string;
    experience?: string;
    skills?: string[];
  }) => {
    try {
      return await request<ResumeResult>('/api/resume/analyze', {
        method: 'POST',
        body: JSON.stringify(payload),
      });
    } catch {
      return generateOfflineResumeAnalysis(payload.career, payload.resume_text || '');
    }
  },

  resumeUpload: async (file: File, career: string) => {
    try {
      const formData = new FormData();
      formData.append('file', file);
      formData.append('career', career);

      return await request<{
        filename: string;
        extracted_length: number;
        text_preview: string;
        analysis: ResumeResult;
        ai_evaluation?: string;
      }>('/api/resume/upload', {
        method: 'POST',
        body: formData,
      });
    } catch {
      const text = await file.text().catch(() => 'Experience in career operations and delivery.');
      const analysis = generateOfflineResumeAnalysis(career, text);
      return {
        filename: file.name,
        extracted_length: text.length,
        text_preview: text.slice(0, 300),
        analysis,
        ai_evaluation: `Offline ATS Analysis complete for ${career}. Resume scanned successfully.`,
      };
    }
  },

  interviewQuestions: async (career: string) => {
    try {
      return await request<{ career: string; questions: InterviewQuestion[] }>(
        `/api/interview/questions/${encodeURIComponent(career)}`
      );
    } catch {
      const questions = await loadCachedInterviewQuestions(career);
      return { career, questions };
    }
  },

  interviewFeedback: async (career: string, question: string, userAnswer: string) => {
    try {
      return await request<InterviewFeedback>('/api/interview/feedback', {
        method: 'POST',
        body: JSON.stringify({ career, question, user_answer: userAnswer }),
      });
    } catch {
      const wordCount = userAnswer.trim().split(/\s+/).length;
      const score = Math.min(95, Math.max(50, Math.round(55 + wordCount * 0.5)));
      return {
        score,
        strengths: [
          'Directly addresses the prompt with clear structure.',
          'Demonstrates professional accountability and practical grounding.',
        ],
        areas_for_improvement: [
          'Add a concrete metric or quantifiable outcome to substantiate your result.',
          `Reference specific frameworks or tools used in modern ${career} teams.`,
        ],
        critique: `Solid response for ${career}. Your answer is well-articulated; incorporating specific metrics will make it exceptional.`,
        sample_answer: `In my experience, approaching this systematically involves setting clear objectives, engaging stakeholders, and validating results using objective metrics.`,
        tips: 'Keep answers concise (under 2 minutes spoken) and follow the STAR methodology.',
      };
    }
  },

  roadmap: async (career: string, level: string = 'all') => {
    try {
      return await request<{ career: string; category?: string; level: string; roadmap: RoadmapPhase[] }>(
        `/api/roadmaps/${encodeURIComponent(career)}?level=${encodeURIComponent(level)}`
      );
    } catch {
      const phases = await getOfflineRoadmap(career);
      const filtered = level === 'all' ? phases : phases.filter((p) => p.level.toLowerCase() === level.toLowerCase());
      return { career, level, roadmap: filtered.length > 0 ? filtered : phases };
    }
  },

  roadmapProgress: async (sessionId: string, career: string) => {
    try {
      return await request<{ session_id: string; career: string; completed_steps: string[] }>(
        `/api/sessions/${encodeURIComponent(sessionId)}/roadmap/${encodeURIComponent(career)}`
      );
    } catch {
      const raw = localStorage.getItem(`careervoice_progress_${career}`);
      const steps: string[] = raw ? JSON.parse(raw) : [];
      return { session_id: sessionId, career, completed_steps: steps };
    }
  },

  saveRoadmapProgress: async (sessionId: string, career: string, completedSteps: string[]) => {
    try {
      return await request<{ session_id: string; career: string; completed_steps: string[] }>(
        `/api/sessions/${encodeURIComponent(sessionId)}/roadmap/${encodeURIComponent(career)}`,
        {
          method: 'PUT',
          body: JSON.stringify({ completed_steps: completedSteps }),
        }
      );
    } catch {
      localStorage.setItem(`careervoice_progress_${career}`, JSON.stringify(completedSteps));
      return { session_id: sessionId, career, completed_steps: completedSteps };
    }
  },

  settings: async (sessionId: string) => {
    try {
      return await request<Record<string, unknown>>(`/api/settings/${encodeURIComponent(sessionId)}`);
    } catch {
      const raw = localStorage.getItem('careervoice_settings');
      return raw ? JSON.parse(raw) : { theme: 'cyber-dark', voice_engine: 'browser', voice_rate: 1.0 };
    }
  },

  saveSettings: async (sessionId: string, settings: Record<string, unknown>) => {
    try {
      return await request<Record<string, unknown>>(`/api/settings/${encodeURIComponent(sessionId)}`, {
        method: 'PUT',
        body: JSON.stringify(settings),
      });
    } catch {
      localStorage.setItem('careervoice_settings', JSON.stringify(settings));
      return settings;
    }
  },

  courses: async (category?: string) => {
    try {
      return await request<{ courses: StudyResource[] }>(
        category ? `/api/courses?category=${encodeURIComponent(category)}` : '/api/courses'
      );
    } catch {
      const all = await loadCachedCourses();
      const filtered = category ? all.filter((c) => c.category?.toLowerCase() === category.toLowerCase()) : all;
      return { courses: filtered };
    }
  },

  searchCourses: async (q: string) => {
    try {
      return await request<{ courses: StudyResource[] }>(`/api/courses/search?q=${encodeURIComponent(q)}`);
    } catch {
      const all = await loadCachedCourses();
      const query = q.toLowerCase().trim();
      const filtered = all.filter(
        (c) =>
          c.title?.toLowerCase().includes(query) ||
          c.skills?.some((s) => s.toLowerCase().includes(query)) ||
          c.provider?.toLowerCase().includes(query)
      );
      return { courses: filtered };
    }
  },

  palettes: async () => {
    try {
      return await request<{ palettes: ColorPalette[] }>('/api/palettes');
    } catch {
      return { palettes: FALLBACK_PALETTES };
    }
  },

  voiceTranscribe: async (audioBlob: Blob): Promise<{ success: boolean; text: string; error?: string }> => {
    const formData = new FormData();
    formData.append('audio_file', audioBlob, 'recording.wav');
    try {
      return await request<{ success: boolean; text: string; error?: string }>('/api/voice/transcribe', {
        method: 'POST',
        body: formData,
      });
    } catch {
      return { success: false, text: '', error: 'Live transcription requires local Python audio backend.' };
    }
  },

  voiceSynthesize: async (text: string, rate: number = 175, engine: string = 'pyttsx3') => {
    try {
      return await request<{ success: boolean; audio_base64: string; format?: string; error?: string }>(
        '/api/voice/synthesize',
        {
          method: 'POST',
          body: JSON.stringify({ text, rate, engine }),
        }
      );
    } catch {
      return {
        success: false,
        audio_base64: '',
        error: 'Offline mode: browser Web Speech synthesis active.',
      };
    }
  },

  auth: {
    register: async (name: string, email: string, password: string) => {
      try {
        return await request<{ status: string; user: User; token: string }>('/api/auth/register', {
          method: 'POST',
          body: JSON.stringify({ name, email, password }),
        });
      } catch {
        const user: User = { id: `user_${Date.now()}`, name, email, is_guest: false };
        localStorage.setItem('careervoice_user', JSON.stringify(user));
        return { status: 'success', user, token: `token_${Date.now()}` };
      }
    },
    login: async (email: string, password: string) => {
      try {
        return await request<{ status: string; user: User; token: string }>('/api/auth/login', {
          method: 'POST',
          body: JSON.stringify({ email, password }),
        });
      } catch {
        const user: User = { id: `user_${Date.now()}`, name: email.split('@')[0], email, is_guest: false };
        localStorage.setItem('careervoice_user', JSON.stringify(user));
        return { status: 'success', user, token: `token_${Date.now()}` };
      }
    },
    guest: async () => {
      try {
        return await request<{ status: string; user: User; token: string }>('/api/auth/guest', {
          method: 'POST',
        });
      } catch {
        const user = getOfflineUser();
        return { status: 'success', user, token: `guest_${Date.now()}` };
      }
    },
    me: async (userId: string) => {
      try {
        return await request<{ user: User }>(`/api/auth/me?user_id=${encodeURIComponent(userId)}`);
      } catch {
        const user = getOfflineUser();
        return { user };
      }
    },
    linkSession: async (userId: string, sessionId: string) => {
      try {
        return await request<{ status: string }>('/api/auth/link-session', {
          method: 'POST',
          body: JSON.stringify({ user_id: userId, session_id: sessionId }),
        });
      } catch {
        return { status: 'success' };
      }
    },
  },
};
