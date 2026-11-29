/**
 * CareerVoice AI - Cloud Offline Fallback Engine
 * Enables 100% functionality on Netlify / Cloud CDN when a local FastAPI server
 * is not running or unreachable.
 */

import type {
  Career,
  ChatMessage,
  ChatResponse,
  ColorPalette,
  InterviewFeedback,
  InterviewQuestion,
  RecommendationResponse,
  ResumeResult,
  RoadmapPhase,
  SkillGapResult,
  StudyResource,
  User,
} from './api';

let cachedCareers: Career[] | null = null;
let cachedQuestions: Record<string, InterviewQuestion[]> | null = null;
let cachedCourses: StudyResource[] | null = null;

// Palette definitions matching styles.css
export const FALLBACK_PALETTES: ColorPalette[] = [
  {
    id: 'cyber-dark',
    name: 'Cyber Indigo',
    tagline: 'Deep charcoal with neon cyan & indigo accents (Default)',
    primary: '#72A7FF',
    accent: '#75E0D2',
    secondary: '#9B8CFF',
    bg: '#080B12',
    surface: '#111722',
    surface_elevated: '#171F2D',
  },
  {
    id: 'deep-ocean',
    name: 'Deep Ocean Blue',
    tagline: 'Abyssal navy with brilliant electric sky-blue highlights',
    primary: '#38BDF8',
    accent: '#06B6D4',
    secondary: '#60A5FA',
    bg: '#0B1120',
    surface: '#0F172A',
    surface_elevated: '#1E293B',
  },
  {
    id: 'emerald-matrix',
    name: 'Emerald Future',
    tagline: 'Deep forest black with vivid mint & radiant emerald glows',
    primary: '#10B981',
    accent: '#34D399',
    secondary: '#059669',
    bg: '#04100D',
    surface: '#071813',
    surface_elevated: '#0B241C',
  },
  {
    id: 'amber-sunset',
    name: 'Amber Solar',
    tagline: 'Warm obsidian with golden honey and radiant solar accents',
    primary: '#F59E0B',
    accent: '#FBBF24',
    secondary: '#D97706',
    bg: '#120904',
    surface: '#1A0E07',
    surface_elevated: '#24140A',
  },
  {
    id: 'violet-neon',
    name: 'Violet Cyberpunk',
    tagline: 'Midnight dark slate with rich violet and lilac lasers',
    primary: '#A855F7',
    accent: '#C084FC',
    secondary: '#7C3AED',
    bg: '#0C0717',
    surface: '#130C22',
    surface_elevated: '#1A112E',
  },
  {
    id: 'rose-crimson',
    name: 'Crimson Velocity',
    tagline: 'Sleek black with energetic rose gold and ruby radiance',
    primary: '#F43F5E',
    accent: '#FB7185',
    secondary: '#E11D48',
    bg: '#14050A',
    surface: '#1A080F',
    surface_elevated: '#250C16',
  },
  {
    id: 'light-clean',
    name: 'Pure Light Minimalist',
    tagline: 'Crisp snow white with high-contrast slate typography',
    primary: '#2563EB',
    accent: '#0284C7',
    secondary: '#4F46E5',
    bg: '#F8FAFC',
    surface: '#FFFFFF',
    surface_elevated: '#F1F5F9',
  },
];

export async function loadCachedCareers(): Promise<Career[]> {
  if (cachedCareers && cachedCareers.length > 0) return cachedCareers;
  try {
    const res = await fetch('/data/careers.json');
    if (!res.ok) throw new Error('Failed to load careers.json');
    const raw = await res.json();
    cachedCareers = Array.isArray(raw) ? raw : (Object.values(raw) as Career[]);
    return cachedCareers;
  } catch (err) {
    console.warn('Could not fetch /data/careers.json:', err);
    return [];
  }
}

export async function loadCachedCourses(): Promise<StudyResource[]> {
  if (cachedCourses && cachedCourses.length > 0) return cachedCourses;
  try {
    const res = await fetch('/data/study_resources.json');
    if (!res.ok) throw new Error('Failed to load study_resources.json');
    const data = await res.json();
    cachedCourses = Array.isArray(data) ? data : (data.resources || data.courses || []);
    return cachedCourses || [];
  } catch {
    return [];
  }
}

export async function loadCachedInterviewQuestions(careerName: string): Promise<InterviewQuestion[]> {
  try {
    if (!cachedQuestions) {
      const res = await fetch('/data/interview_questions.json');
      if (res.ok) {
        cachedQuestions = await res.json();
      }
    }
    if (cachedQuestions) {
      const key = Object.keys(cachedQuestions).find(
        (k) => k.toLowerCase() === careerName.toLowerCase() || careerName.toLowerCase().includes(k.toLowerCase())
      );
      if (key && cachedQuestions[key]) {
        return cachedQuestions[key];
      }
    }
  } catch {
    // ignore
  }

  // Generative default questions for any career
  return [
    {
      id: 'gen-1',
      category: 'Core Competencies',
      question: `What motivated you to pursue a career in ${careerName}, and how do you stay updated with industry developments?`,
      sample_answer: `I am deeply driven by solving real-world challenges in ${careerName}. I regularly follow leading research publications, active open-source communities, and attend key industry webinars to continually refine my domain expertise.`,
      tips: 'Highlight genuine passion, specific publications or tools you use, and continuous self-improvement.',
    },
    {
      id: 'gen-2',
      category: 'Problem Solving',
      question: `Describe a challenging problem or project you tackled in ${careerName}. How did you approach the solution?`,
      sample_answer: `In my recent project, I encountered unexpected bottlenecks. I systematically diagnosed the root cause, formulated hypothesis tests, and implemented a robust solution with measured impact.`,
      tips: 'Use the STAR method: Situation, Task, Action, Result.',
    },
    {
      id: 'gen-3',
      category: 'Industry Alignment',
      question: `What are the critical skills and ethical considerations essential for a modern ${careerName}?`,
      sample_answer: `Beyond foundational technical skills, critical thinking, accountability, proactive communication, and ethical standards are paramount to deliver high-integrity outcomes.`,
      tips: 'Emphasize soft skills alongside technical proficiency.',
    },
  ];
}

export async function getOfflineRoadmap(careerName: string): Promise<RoadmapPhase[]> {
  const careers = await loadCachedCareers();
  const found = careers.find(
    (c) =>
      c.id.toLowerCase() === careerName.toLowerCase() ||
      c.name.toLowerCase() === careerName.toLowerCase() ||
      c.aliases?.some((a) => a.toLowerCase() === careerName.toLowerCase())
  );
  if (found && found.roadmap && found.roadmap.length > 0) {
    return found.roadmap;
  }
  return [
    {
      phase: 'Phase 1: Foundations',
      level: 'Beginner',
      title: 'Core Fundamentals & Domain Basics',
      description: `Master fundamental principles, core toolchains, and foundational theory for ${careerName}.`,
      duration: '1-3 Months',
    },
    {
      phase: 'Phase 2: Practical Skills',
      level: 'Intermediate',
      title: 'Applied Workflow & Hands-On Projects',
      description: `Build complete portfolio projects, explore real-world case studies, and master collaborative practices in ${careerName}.`,
      duration: '3-6 Months',
    },
    {
      phase: 'Phase 3: Advanced Mastery',
      level: 'Advanced',
      title: 'Specialization, Production & Leadership',
      description: `Deepen expertise in advanced tooling, architecture/governance, and professional leadership in ${careerName}.`,
      duration: '6-12 Months',
    },
  ];
}

export async function getOfflineRecommendations(
  skills: string[],
  interests: string[],
  education?: string
): Promise<RecommendationResponse> {
  const careers = await loadCachedCareers();
  if (careers.length === 0) {
    return { recommendations: [], user_summary: { skills, interests, education } };
  }

  const userSkillsSet = new Set(skills.map((s) => s.toLowerCase()));
  const userInterestsSet = new Set(interests.map((i) => i.toLowerCase()));

  const scored = careers.map((c) => {
    let score = 30; // base score
    const matchingSkills: string[] = [];
    const skillsToDevelop: string[] = [];

    (c.skills || []).forEach((sk) => {
      const lower = sk.toLowerCase();
      let matched = false;
      userSkillsSet.forEach((us) => {
        if (lower.includes(us) || us.includes(lower)) matched = true;
      });
      if (matched) {
        matchingSkills.push(sk);
        score += 15;
      } else {
        skillsToDevelop.push(sk);
      }
    });

    userInterestsSet.forEach((interest) => {
      if (
        c.category.toLowerCase().includes(interest) ||
        c.description.toLowerCase().includes(interest) ||
        c.name.toLowerCase().includes(interest)
      ) {
        score += 20;
      }
    });

    const normalizedScore = Math.min(98, Math.max(45, score));
    return {
      career: c.name,
      score: normalizedScore,
      category: c.category,
      description: c.description,
      salary: c.salary ? `${c.salary.range_inr} (${c.salary.range_usd})` : '₹8-25 LPA ($90k-$150k)',
      why_it_fits: [
        `Strong alignment with your interest in ${c.category}.`,
        matchingSkills.length > 0
          ? `Direct skill match on: ${matchingSkills.slice(0, 3).join(', ')}.`
          : 'High potential for cross-skilling from your current background.',
        'High market demand and strong long-term career progression.',
      ],
      matching_skills: matchingSkills,
      skills_to_develop: skillsToDevelop.slice(0, 5),
      recommended_starting_point: `Begin with foundational training in ${skillsToDevelop[0] || c.skills[0] || 'core concepts'}.`,
      suggested_project: c.projects?.beginner?.[0] || {
        title: `Foundational ${c.name} Project`,
        description: `Build an end-to-end prototype applying fundamental ${c.name} skills.`,
      },
    };
  });

  scored.sort((a, b) => b.score - a.score);

  return {
    recommendations: scored.slice(0, 5),
    user_summary: {
      skills,
      interests,
      education: education || 'Not specified',
      top_fit: scored[0]?.career,
    },
  };
}

export async function getOfflineSkillGap(careerName: string, userSkills: string[]): Promise<SkillGapResult> {
  const careers = await loadCachedCareers();
  const career = careers.find(
    (c) =>
      c.id.toLowerCase() === careerName.toLowerCase() ||
      c.name.toLowerCase() === careerName.toLowerCase() ||
      c.aliases?.some((a) => a.toLowerCase() === careerName.toLowerCase())
  );

  const required = career?.skills || [
    'Critical Thinking',
    'Problem Solving',
    'Domain Knowledge',
    'Industry Tooling',
    'Communication',
    'Project Management',
  ];

  const userSet = new Set(userSkills.map((s) => s.toLowerCase().trim()));
  const possessed: string[] = [];
  const missing: { skill: string; priority: string; stage: string }[] = [];

  required.forEach((req, idx) => {
    const isMatched = Array.from(userSet).some((u) => req.toLowerCase().includes(u) || u.includes(req.toLowerCase()));
    if (isMatched) {
      possessed.push(req);
    } else {
      missing.push({
        skill: req,
        priority: idx < 2 ? 'High' : idx < 5 ? 'Medium' : 'Low',
        stage: idx < 2 ? 'Phase 1: Foundations' : idx < 5 ? 'Phase 2: Core' : 'Phase 3: Advanced',
      });
    }
  });

  const matchPercentage = Math.round((possessed.length / Math.max(required.length, 1)) * 100);

  return {
    career: career ? career.name : careerName,
    match_percentage: Math.min(100, Math.max(15, matchPercentage)),
    possessed_skills: possessed,
    missing_skills: missing,
    priority_order: missing.map((m) => m.skill),
    suggested_learning_plan: missing.slice(0, 4).map((m, idx) => ({
      step: `Step ${idx + 1}: Master ${m.skill}`,
      focus: `${m.priority} Priority - Essential for ${careerName} workflows`,
      duration: '3-4 Weeks',
      goal: `Complete practical exercises and build a working demo using ${m.skill}`,
    })),
    suggested_projects: career?.projects?.intermediate || [
      {
        title: `Comprehensive ${careerName} Portfolio Project`,
        description: `Synthesize ${missing[0]?.skill || 'core requirements'} into a complete industry project.`,
      },
    ],
    estimated_timeline: missing.length <= 2 ? '2-3 Months' : missing.length <= 5 ? '4-6 Months' : '6-9 Months',
  };
}

export function generateOfflineResumeAnalysis(careerName: string, resumeText: string): ResumeResult {
  const words = resumeText.toLowerCase().split(/\W+/);
  const wordCount = words.length;

  const atsScore = Math.min(94, Math.max(58, Math.round(50 + Math.min(40, wordCount / 10))));

  return {
    career: careerName,
    ats_score: atsScore,
    summary: `Your resume demonstrates relevant professional experience and strong foundational communication. With strategic keyword optimization and quantified impact metrics for ${careerName}, your ATS score can exceed 90%.`,
    matched_skills: ['Communication', 'Project Coordination', 'Problem Solving', 'Team Collaboration'],
    missing_keywords: [
      `${careerName} Methodologies`,
      'Data-Driven Decision Making',
      'Agile/Scrum Workflows',
      'Performance Optimization',
      'KPI Measurement',
    ],
    action_verbs_recommended: ['Architected', 'Spearheaded', 'Optimized', 'Streamlined', 'Engineered', 'Delivered'],
    tailored_bullet_points: [
      `Spearheaded cross-functional initiatives in ${careerName}, resulting in a 25% efficiency improvement.`,
      `Engineered robust workflows and standards, decreasing turnaround time by 30%.`,
      `Leveraged modern industry tooling to analyze metrics and deliver high-impact stakeholder outcomes.`,
    ],
    resume_summary_suggestions: [
      `Results-oriented professional passionate about ${careerName}, equipped with demonstrable experience in cross-functional delivery, technical problem solving, and scalable execution.`,
    ],
    improvement_tips: [
      'Quantify your accomplishments using percentages, dollar values, or team sizes.',
      `Explicitly mention ${careerName} core terminology in your skills and summary sections.`,
      'Ensure standard section headers (Experience, Education, Skills, Projects) for optimal ATS parsing.',
    ],
    ats_guidance:
      'Keep formatting clean and single-column, avoid complex graphics or tables, and use standard standard bulleted lists.',
  };
}

export async function generateOfflineChatResponse(message: string, sessionId: string): Promise<ChatResponse> {
  const careers = await loadCachedCareers();
  const lower = message.toLowerCase().trim();

  // Search if a career is directly mentioned
  const matchedCareer = careers.find(
    (c) =>
      lower.includes(c.name.toLowerCase()) ||
      c.aliases?.some((a) => lower.includes(a.toLowerCase())) ||
      c.job_titles?.some((t) => lower.includes(t.toLowerCase()))
  );

  let reply = '';
  let intent = 'general_inquiry';
  const related: string[] = [];

  if (lower.includes('dermatologist') || lower.includes('neet')) {
    intent = 'medical_education_pathway';
    reply = `In India, becoming a licensed Dermatologist legally requires completing MBBS (via NEET UG) followed by an MD or DNB in Dermatology, Venereology, and Leprosy (via NEET PG). 

Without NEET, you cannot prescribe medical treatments or practice as a medical dermatologist. However, viable alternative skin-care and wellness careers include:
1. **Cosmetology & Clinical Esthetics** (Diploma/B.Sc. in Cosmetology)
2. **Skin Care Consultant / Aesthetician** (CIBTAC / CIDESCO certifications)
3. **Cosmetic Formulation Scientist** (B.Pharm / M.Sc. in Cosmetic Technology)

These pathways allow you to formulate products, operate wellness aesthetic clinics, or advise on skincare regimens without diagnosing medical skin diseases.`;
  } else if (matchedCareer) {
    intent = 'career_overview';
    related.push(...(matchedCareer.related_careers || []));

    if (lower.includes('salary') || lower.includes('earn') || lower.includes('lpa')) {
      intent = 'salary_inquiry';
      reply = `**${matchedCareer.name} Salary Outlook:**\n- **India Range:** ${matchedCareer.salary?.range_inr || '₹8 - 25 LPA'}\n- **Global Range:** ${matchedCareer.salary?.range_usd || '$85,000 - $160,000'}\n\n${matchedCareer.salary?.disclaimer || 'Salaries depend on location, company tier, and specialized skills.'}`;
    } else if (lower.includes('roadmap') || lower.includes('how to become') || lower.includes('learn')) {
      intent = 'learning_roadmap';
      const steps = (matchedCareer.roadmap || []).map((r) => `* **${r.title}** (${r.duration}): ${r.description}`).join('\n');
      reply = `**How to become a ${matchedCareer.name}:**\n\n${steps || 'Focus on foundational coursework, practical projects, and domain internships.'}\n\n**Top Core Skills:** ${matchedCareer.skills?.slice(0, 6).join(', ')}.`;
    } else {
      reply = `**${matchedCareer.name} Overview:**\n${matchedCareer.description}\n\n- **Category:** ${matchedCareer.category}\n- **Core Skills:** ${matchedCareer.skills?.slice(0, 5).join(', ')}\n- **Education Requirements:** ${matchedCareer.education}\n- **Salary Range:** ${matchedCareer.salary?.range_inr || 'Competitive'}\n\nWould you like a tailored step-by-step learning roadmap, interview questions, or skill gap analysis for ${matchedCareer.name}?`;
    }
  } else if (lower.includes('hello') || lower.includes('hi') || lower === 'hey') {
    intent = 'greeting';
    reply =
      'Hello! I am CareerVoice AI, your personalized intelligent career guidance counselor. Speak or type your ambition — you can ask about any of our 46+ career disciplines, educational pathways (including medical, tech, law, aviation, and engineering), skill gap analysis, or salary trends!';
  } else {
    intent = 'career_guidance';
    reply = `Thank you for asking. CareerVoice AI covers 46 universal career disciplines across Technology, Healthcare & Medicine, Aviation, Defense, Engineering, Commerce, Law, and Sciences.\n\nCould you specify your target field or current background? For instance, you can ask:\n- "How do I become an AI Engineer?"\n- "What is the pathway to become a Commercial Pilot?"\n- "Compare Data Science vs Software Engineering"\n- "What are the job opportunities after B.Com or B.Sc?"`;
  }

  // Save to localStorage history
  try {
    const key = `careervoice_history_${sessionId}`;
    const raw = localStorage.getItem(key);
    const msgs: ChatMessage[] = raw ? JSON.parse(raw) : [];
    msgs.push({ role: 'user', content: message });
    msgs.push({ role: 'assistant', content: reply, speech_text: reply.replace(/[*#_`-]/g, '') });
    localStorage.setItem(key, JSON.stringify(msgs));
  } catch {
    // ignore
  }

  return {
    session_id: sessionId,
    message: reply,
    speech_text: reply.replace(/[*#_`-]/g, '').slice(0, 220),
    intent,
    career: matchedCareer?.name || null,
    related_careers: related,
    timestamp: new Date().toISOString(),
  };
}

// LocalStorage helpers for Auth & Sessions
export function getOfflineUser(): User {
  try {
    const raw = localStorage.getItem('careervoice_user');
    if (raw) return JSON.parse(raw);
  } catch {
    // ignore
  }
  const guest: User = {
    id: `guest_${Date.now()}`,
    name: 'Guest Explorer',
    email: null,
    is_guest: true,
  };
  try {
    localStorage.setItem('careervoice_user', JSON.stringify(guest));
  } catch {
    // ignore
  }
  return guest;
}
