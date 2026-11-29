import React, { useState } from 'react';
import {
  Mic,
  ArrowRight,
  Sparkles,
  Compass,
  Map,
  FileText,
  Briefcase,
  Layers,
  CheckCircle2,
  Cpu,
  Database,
  ShieldCheck,
  BookOpen,
} from 'lucide-react';
import { NavTab } from '../components/Sidebar';
import { ThreeDIcon } from '../components/ThreeDIcon';

interface DashboardPageProps {
  onSelectTab: (tab: NavTab) => void;
  onSendPrompt: (prompt: string, startWithVoice?: boolean) => void;
  onStartVoice: () => void;
  isListening: boolean;
}

export const DashboardPage: React.FC<DashboardPageProps> = ({
  onSelectTab,
  onSendPrompt,
  onStartVoice,
  isListening,
}) => {
  const [customInput, setCustomInput] = useState('');

  const suggestedCards = [
    {
      title: 'How do I become an AI Engineer?',
      category: 'Roadmap & Skills',
      icon: Cpu,
      color: 'from-blue-500/20 to-indigo-500/20 text-primary-light',
    },
    {
      title: 'Which technology career is right for me?',
      category: 'Assessment',
      icon: Sparkles,
      color: 'from-emerald-500/20 to-teal-500/20 text-accent',
    },
    {
      title: 'Create a roadmap to become a Full Stack Developer.',
      category: 'Learning Path',
      icon: Map,
      color: 'from-purple-500/20 to-violet-500/20 text-secondary',
    },
    {
      title: 'What skills should I learn in 2026?',
      category: 'Industry Outlook',
      icon: Layers,
      color: 'from-cyan-500/20 to-blue-500/20 text-primary',
    },
    {
      title: 'Compare Data Science and AI Engineering.',
      category: 'Career Comparison',
      icon: Database,
      color: 'from-amber-500/20 to-orange-500/20 text-amber-300',
    },
    {
      title: 'Help me prepare for my first internship.',
      category: 'Career Launch',
      icon: Briefcase,
      color: 'from-rose-500/20 to-pink-500/20 text-rose-300',
    },
  ];

  const handleCustomSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (customInput.trim()) {
      onSendPrompt(customInput.trim());
    }
  };

  return (
    <div className="p-4 md:p-8 max-w-6xl mx-auto space-y-8 animate-fadeIn">
      {/* Hero Section */}
      <div className="relative overflow-hidden rounded-2xl bg-gradient-to-br from-surface-elevated via-surface to-background border border-surface-border p-6 md:p-10 shadow-2xl flex flex-col lg:flex-row items-center justify-between gap-8">
        <div className="absolute top-0 right-0 w-96 h-96 bg-primary/10 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute bottom-0 left-1/3 w-80 h-80 bg-accent/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 max-w-2xl space-y-4">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-primary/10 border border-primary/20 text-primary-light text-xs font-medium">
            <span className="w-2 h-2 rounded-full bg-accent animate-pulse" />
            Intelligent AI Career Guidance Platform
          </div>

          <h2 className="text-2xl md:text-4xl font-extrabold text-white tracking-tight leading-tight">
            Your future starts with a conversation.
          </h2>

          <p className="text-text-secondary text-sm md:text-base leading-relaxed">
            Explore 25+ cutting-edge careers, discover high-impact skills, analyze gaps, and build tailored roadmaps with real-time voice and text interaction.
          </p>

          {/* Interactive Input Bar */}
          <form onSubmit={handleCustomSubmit} className="pt-2 flex flex-col sm:flex-row gap-2.5">
            <div className="relative flex-1">
              <input
                type="text"
                value={customInput}
                onChange={(e) => setCustomInput(e.target.value)}
                placeholder="Ask anything, e.g. 'What skills do I need to become a Data Scientist?'"
                className="w-full h-12 pl-4 pr-12 rounded-xl text-xs md:text-sm placeholder:text-text-secondary focus:outline-none focus:ring-2 focus:ring-primary/40 transition-all shadow-inner font-medium"
                style={{
                  backgroundColor: 'var(--input-bg)',
                  color: 'var(--input-text)',
                  borderColor: 'var(--input-border)',
                  borderWidth: '1px',
                  borderStyle: 'solid',
                }}
              />
              <button
                type="button"
                onClick={onStartVoice}
                className={`absolute right-2 top-2 h-8 w-8 rounded-lg flex items-center justify-center transition-all ${
                  isListening
                    ? 'bg-accent text-background animate-pulse'
                    : 'bg-surface-elevated text-primary hover:bg-primary/20'
                }`}
                title={isListening ? 'Listening...' : 'Speak your question'}
              >
                <Mic className="w-4 h-4" />
              </button>
            </div>

            <button
              type="submit"
              disabled={!customInput.trim()}
              className="h-12 px-5 rounded-xl bg-gradient-to-r from-primary to-primary-dark text-white font-medium text-xs md:text-sm flex items-center justify-center gap-2 hover:opacity-90 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-glow-primary"
            >
              <span>Ask Counselor</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          </form>

          {/* Voice Prompt Action Pill */}
          <div className="pt-1 flex items-center gap-3">
            <button
              onClick={onStartVoice}
              className={`inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full text-xs font-medium border transition-all ${
                isListening
                  ? 'bg-accent text-background border-accent shadow-glow-accent'
                  : 'bg-surface-elevated/80 border-surface-border text-text-primary hover:border-accent hover:text-accent'
              }`}
            >
              <Mic className="w-3.5 h-3.5 text-accent" />
              <span>{isListening ? 'Listening now... (Speak your question)' : 'Speak Your Ambition'}</span>
            </button>
            <span className="text-[11px] text-text-secondary">Speech recognition & audio responses enabled</span>
          </div>
        </div>

        {/* 3D Interactive Floating Voice Orb */}
        <div className="hidden lg:flex flex-col items-center justify-center relative flex-shrink-0">
          <div
            className="w-36 h-36 rounded-full orb-3d flex items-center justify-center cursor-pointer transform hover:scale-105 transition-all shadow-2xl relative"
            onClick={onStartVoice}
            title="Click to speak with CareerVoice AI"
          >
            <div className="w-20 h-20 rounded-full orb-inner-glow flex items-center justify-center">
              <Mic className="w-9 h-9 text-white animate-pulse" />
            </div>
            <span className="absolute -inset-3 rounded-full border border-primary/30 animate-ping pointer-events-none opacity-30" />
          </div>
          <span className="text-[11px] font-mono text-text-muted mt-3">Interactive 3D Voice Core</span>
        </div>
      </div>

      {/* Suggested Questions Grid */}
      <div className="space-y-3">
        <div className="flex items-center justify-between">
          <h3 className="text-sm font-semibold text-white tracking-wide flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-accent" />
            <span>Suggested Inquiries</span>
          </h3>
          <span className="text-[11px] text-text-secondary">Click any prompt to launch into counselor chat</span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3.5">
          {suggestedCards.map((card, idx) => {
            const Icon = card.icon;
            return (
              <button
                key={idx}
                onClick={() => onSendPrompt(card.title)}
                className="card-3d group p-4 rounded-xl bg-surface border border-surface-border hover:border-primary/40 text-left transition-all duration-200 flex flex-col justify-between"
              >
                <div className="space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="text-[10px] font-mono uppercase tracking-wider text-text-secondary">
                      {card.category}
                    </span>
                    <div className={`p-1.5 rounded-lg bg-gradient-to-br ${card.color}`}>
                      <Icon className="w-3.5 h-3.5" />
                    </div>
                  </div>
                  <p className="text-xs font-medium text-text-primary group-hover:text-primary-light transition-colors leading-snug">
                    "{card.title}"
                  </p>
                </div>
                <div className="mt-3 flex items-center gap-1 text-[11px] text-primary opacity-0 group-hover:opacity-100 transition-opacity">
                  <span>Ask this</span>
                  <ArrowRight className="w-3 h-3" />
                </div>
              </button>
            );
          })}
        </div>
      </div>

      {/* Online Study Hub Banner */}
      <div className="rounded-2xl glass-panel p-5 md:p-6 border border-surface-border flex flex-col md:flex-row items-center justify-between gap-5 card-3d">
        <div className="flex items-center gap-4">
          <ThreeDIcon kind="courses" size="lg" />
          <div>
            <div className="inline-flex items-center gap-1.5 text-[11px] font-mono text-accent uppercase font-bold tracking-wider mb-1">
              <Sparkles className="w-3 h-3 text-accent" />
              <span>Certified Courses & Web Scraped Hub</span>
            </div>
            <h3 className="text-base font-bold text-white">
              Explore 18+ Top Online Courses from Harvard, DeepLearning.AI & freeCodeCamp
            </h3>
            <p className="text-xs text-text-secondary mt-0.5 max-w-xl">
              Curated free and certified university learning paths with verified links, course syllabi, and direct platform access.
            </p>
          </div>
        </div>
        <button
          onClick={() => onSelectTab('courses')}
          className="whitespace-nowrap px-4 py-2.5 rounded-xl bg-primary hover:bg-primary-hover text-white text-xs font-semibold flex items-center gap-2 transition-all shadow-md shadow-primary/20 flex-shrink-0"
        >
          <span>Browse Study Hub</span>
          <ArrowRight className="w-4 h-4" />
        </button>
      </div>

      {/* Core Platform Modules Shortcut */}
      <div className="space-y-3">
        <h3 className="text-sm font-semibold text-white tracking-wide">
          Counselor Feature Suite
        </h3>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
          <div
            onClick={() => onSelectTab('explorer')}
            className="cursor-pointer p-4 rounded-xl bg-surface border border-surface-border hover:border-primary/50 hover:bg-surface-elevated transition-all"
          >
            <Compass className="w-6 h-6 text-primary mb-2" />
            <h4 className="text-xs font-semibold text-white">Career Explorer</h4>
            <p className="text-[11px] text-text-secondary mt-1">
              Search 25+ software, AI, security, and design career specifications.
            </p>
          </div>

          <div
            onClick={() => onSelectTab('roadmaps')}
            className="cursor-pointer p-4 rounded-xl bg-surface border border-surface-border hover:border-accent/50 hover:bg-surface-elevated transition-all"
          >
            <Map className="w-6 h-6 text-accent mb-2" />
            <h4 className="text-xs font-semibold text-white">Interactive Roadmaps</h4>
            <p className="text-[11px] text-text-secondary mt-1">
              Progressive stages and personal milestone checklist stored to SQLite.
            </p>
          </div>

          <div
            onClick={() => onSelectTab('resume')}
            className="cursor-pointer p-4 rounded-xl bg-surface border border-surface-border hover:border-secondary/50 hover:bg-surface-elevated transition-all"
          >
            <FileText className="w-6 h-6 text-secondary mb-2" />
            <h4 className="text-xs font-semibold text-white">ATS Resume Assistant</h4>
            <p className="text-[11px] text-text-secondary mt-1">
              Analyze ATS keyword alignment and generate tailored bullet points.
            </p>
          </div>

          <div
            onClick={() => onSelectTab('interview')}
            className="cursor-pointer p-4 rounded-xl bg-surface border border-surface-border hover:border-amber-400/50 hover:bg-surface-elevated transition-all"
          >
            <Briefcase className="w-6 h-6 text-amber-400 mb-2" />
            <h4 className="text-xs font-semibold text-white">Interview Lab</h4>
            <p className="text-[11px] text-text-secondary mt-1">
              Practice career questions with speech or text and get instant scores.
            </p>
          </div>
        </div>
      </div>

      {/* Trust & Architecture Badge */}
      <div className="p-4 rounded-xl bg-surface-elevated/40 border border-surface-border flex flex-wrap items-center justify-between gap-4 text-xs text-text-secondary">
        <div className="flex items-center gap-2">
          <ShieldCheck className="w-4 h-4 text-emerald-400" />
          <span>Local SQLite Session Persistence</span>
        </div>
        <div className="flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 text-primary" />
          <span>Transparent Rule-Based NLP & Extensible Architecture</span>
        </div>
        <div className="flex items-center gap-2">
          <Sparkles className="w-4 h-4 text-accent" />
          <span>Web Speech STT/TTS with pyttsx3 Server Fallback</span>
        </div>
      </div>
    </div>
  );
};
