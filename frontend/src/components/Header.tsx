import React from 'react';
import { Volume2, VolumeX, Trash2, Menu, User, ShieldCheck } from 'lucide-react';
import { VoiceIndicator } from './VoiceIndicator';
import { PaletteSwitcher } from './PaletteSwitcher';
import { NavTab } from './Sidebar';
import { User as UserType } from '../api';

interface HeaderProps {
  currentTab: NavTab;
  currentTheme: string;
  onThemeChange: (themeId: string) => void;
  isListening: boolean;
  isSpeaking: boolean;
  speechError: string | null;
  onToggleListen: () => void;
  onStopSpeak: () => void;
  autoSpeak: boolean;
  onToggleAutoSpeak: () => void;
  onClearHistory: () => void;
  onOpenMobileMenu?: () => void;
  currentUser?: UserType | null;
  onOpenAuth?: () => void;
}

const TAB_TITLES: Record<NavTab, { title: string; subtitle: string }> = {
  dashboard: {
    title: 'Career Dashboard',
    subtitle: 'Explore careers, personalized insights, and guided technology pathways',
  },
  counselor: {
    title: 'AI Career Counselor',
    subtitle: 'Real-time conversational voice and text career advisory with intelligent RAG',
  },
  explorer: {
    title: 'Career Explorer',
    subtitle: 'Browse 25+ comprehensive engineering, AI, and product career blueprints',
  },
  roadmaps: {
    title: 'Career Roadmaps',
    subtitle: 'Interactive progressive learning stages and milestone checklists',
  },
  courses: {
    title: 'Online Study Hub & Courses',
    subtitle: 'Curated courses from Harvard, DeepLearning.AI, freeCodeCamp, MIT & Coursera',
  },
  recommendations: {
    title: 'Smart Career Recommendations',
    subtitle: 'Transparent rule-based compatibility matching your skills and interests',
  },
  'skill-gap': {
    title: 'Skill Gap Analysis',
    subtitle: 'Targeted comparison of your current skills against industry requirements',
  },
  resume: {
    title: 'ATS Resume Assistant',
    subtitle: 'ATS keyword scoring, Google XYZ bullet points, and summary generator',
  },
  interview: {
    title: 'Interview Lab',
    subtitle: 'Practice technical & HR questions with automated feedback and scoring',
  },
  settings: {
    title: 'Application Settings',
    subtitle: 'Configure speech synthesis voices, input modes, color palettes, and session storage',
  },
};

export const Header: React.FC<HeaderProps> = ({
  currentTab,
  currentTheme,
  onThemeChange,
  isListening,
  isSpeaking,
  speechError,
  onToggleListen,
  onStopSpeak,
  autoSpeak,
  onToggleAutoSpeak,
  onClearHistory,
  onOpenMobileMenu,
  currentUser,
  onOpenAuth,
}) => {
  const info = TAB_TITLES[currentTab] || { title: 'CareerVoice AI', subtitle: '' };

  return (
    <header className="h-16 bg-surface/80 backdrop-blur-md border-b border-surface-border sticky top-0 z-30 px-4 md:px-8 flex items-center justify-between">
      {/* Title & Mobile trigger */}
      <div className="flex items-center gap-3">
        {onOpenMobileMenu && (
          <button
            onClick={onOpenMobileMenu}
            className="p-1.5 rounded-lg text-text-secondary hover:text-white md:hidden"
            title="Open navigation menu"
          >
            <Menu className="w-5 h-5" />
          </button>
        )}
        <div>
          <h1 className="text-sm md:text-base font-bold text-white tracking-tight">{info.title}</h1>
          <p className="text-[11px] text-text-secondary hidden sm:block truncate max-w-[360px]">
            {info.subtitle}
          </p>
        </div>
      </div>

      {/* Voice Status, Palette Switcher & Quick Actions */}
      <div className="flex items-center gap-2.5">
        {/* User Account / Profile Badge */}
        {onOpenAuth && (
          <button
            onClick={onOpenAuth}
            className="flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg glass-panel hover:border-primary transition-all text-xs font-medium text-text-primary group shadow-sm"
            title={currentUser && !currentUser.is_guest ? `Signed in as ${currentUser.name}` : "Sign In or View Account"}
          >
            <div className="w-5 h-5 rounded-full bg-primary/20 text-primary font-bold flex items-center justify-center text-[10px]">
              {currentUser ? currentUser.name.charAt(0).toUpperCase() : 'G'}
            </div>
            <span className="hidden lg:inline text-[11px] font-medium max-w-[110px] truncate">
              {currentUser ? currentUser.name : 'Guest'}
            </span>
          </button>
        )}

        {/* Dynamic Color Palette Switcher */}
        <PaletteSwitcher currentTheme={currentTheme} onThemeChange={onThemeChange} />

        {/* Dynamic Voice Waveform & Status */}
        <VoiceIndicator
          isListening={isListening}
          isSpeaking={isSpeaking}
          error={speechError}
          onToggleListen={onToggleListen}
          onStopSpeak={onStopSpeak}
        />

        {/* Auto-Speak Toggle */}
        <button
          onClick={onToggleAutoSpeak}
          className={`flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-medium border transition-colors ${
            autoSpeak
              ? 'bg-accent/15 border-accent/40 text-accent font-semibold'
              : 'bg-surface-elevated border-surface-border text-text-secondary hover:text-white'
          }`}
          title={autoSpeak ? 'Auto-speak responses is enabled' : 'Auto-speak responses is disabled'}
        >
          {autoSpeak ? <Volume2 className="w-3.5 h-3.5 text-accent" /> : <VolumeX className="w-3.5 h-3.5" />}
          <span className="hidden xl:inline text-[11px]">Auto-Speak</span>
        </button>

        {/* Clear Chat Shortcut (visible on counselor tab) */}
        {currentTab === 'counselor' && (
          <button
            onClick={onClearHistory}
            className="p-1.5 rounded-lg bg-surface-elevated border border-surface-border text-text-secondary hover:text-red-400 hover:border-red-400/30 transition-colors"
            title="Clear conversation history"
          >
            <Trash2 className="w-4 h-4" />
          </button>
        )}
      </div>
    </header>
  );
};
