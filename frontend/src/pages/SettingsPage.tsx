import React, { useState } from 'react';
import {
  Settings,
  Volume2,
  Database,
  Trash2,
  RefreshCw,
  Check,
  Shield,
  Info,
  Palette,
  Sparkles,
} from 'lucide-react';
import { PALETTES, ThemeOption } from '../components/PaletteSwitcher';

interface SettingsPageProps {
  sessionId: string;
  onUpdateSessionId: (newId: string) => void;
  onClearHistory: () => void;
  voices: SpeechSynthesisVoice[];
  selectedVoice: string;
  onSelectVoice: (voiceName: string) => void;
  speechRate: number;
  onUpdateSpeechRate: (rate: number) => void;
  autoSpeak: boolean;
  onToggleAutoSpeak: () => void;
  onTestVoice: () => void;
  currentTheme: string;
  onThemeChange: (themeId: string) => void;
}

export const SettingsPage: React.FC<SettingsPageProps> = ({
  sessionId,
  onUpdateSessionId,
  onClearHistory,
  voices,
  selectedVoice,
  onSelectVoice,
  speechRate,
  onUpdateSpeechRate,
  autoSpeak,
  onToggleAutoSpeak,
  onTestVoice,
  currentTheme,
  onThemeChange,
}) => {
  const [sessionInput, setSessionInput] = useState(sessionId);
  const [isCopied, setIsCopied] = useState(false);
  const [clearedNotice, setClearedNotice] = useState(false);

  const handleApplySession = (e: React.FormEvent) => {
    e.preventDefault();
    if (sessionInput.trim()) {
      onUpdateSessionId(sessionInput.trim());
    }
  };

  const generateNewSession = () => {
    const newId = `session-${Math.random().toString(36).substring(2, 9)}`;
    setSessionInput(newId);
    onUpdateSessionId(newId);
  };

  const copySessionId = () => {
    navigator.clipboard.writeText(sessionId);
    setIsCopied(true);
    setTimeout(() => setIsCopied(false), 2000);
  };

  const handleClear = () => {
    if (window.confirm('Are you sure you want to clear conversation history for this session?')) {
      onClearHistory();
      setClearedNotice(true);
      setTimeout(() => setClearedNotice(false), 3000);
    }
  };

  return (
    <div className="p-4 md:p-8 max-w-4xl mx-auto space-y-6 animate-fadeIn">
      {/* Header */}
      <div className="space-y-1">
        <div className="flex items-center gap-2 text-xs font-mono text-primary">
          <Settings className="w-4 h-4" />
          <span>CONFIGURATION & PREFERENCES</span>
        </div>
        <h2 className="text-xl md:text-2xl font-bold text-white tracking-tight">
          Application Settings
        </h2>
        <p className="text-xs text-text-secondary">
          Configure UI color palettes, real-time voice synthesis options, offline SQLite session contexts, and audio triggers.
        </p>
      </div>

      {/* Visual Color Palette Card */}
      <div className="p-6 rounded-2xl glass-panel border border-surface-border space-y-4">
        <div className="flex items-center justify-between">
          <h3 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
            <Palette className="w-4 h-4 text-primary" />
            Visual UI Color Palette
          </h3>
          <span className="text-[11px] text-text-muted">Instant Dynamic Recolor</span>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3.5 pt-1">
          {PALETTES.map((pal) => {
            const isSelected = pal.id === currentTheme;
            return (
              <button
                key={pal.id}
                onClick={() => onThemeChange(pal.id)}
                className={`card-3d p-4 rounded-xl border text-left transition-all ${
                  isSelected
                    ? 'bg-surface-elevated border-primary shadow-lg shadow-primary/20 ring-1 ring-primary'
                    : 'bg-surface border-surface-border hover:border-surface-border/80'
                }`}
              >
                <div className="flex items-center justify-between mb-3">
                  <div className="flex items-center -space-x-1.5">
                    <span
                      className="w-5 h-5 rounded-full border border-black/40 shadow-sm"
                      style={{ backgroundColor: pal.primary }}
                    />
                    <span
                      className="w-5 h-5 rounded-full border border-black/40 shadow-sm"
                      style={{ backgroundColor: pal.accent }}
                    />
                    <span
                      className="w-5 h-5 rounded-full border border-black/40 shadow-sm"
                      style={{ backgroundColor: pal.secondary }}
                    />
                  </div>
                  {isSelected && (
                    <span className="flex items-center gap-1 text-[10px] font-mono text-primary bg-primary/10 px-2 py-0.5 rounded-full font-bold">
                      <Check className="w-3 h-3" />
                      ACTIVE
                    </span>
                  )}
                </div>
                <div className="font-bold text-sm text-white">{pal.name}</div>
                <div className="text-[11px] text-text-secondary mt-0.5">{pal.tagline}</div>
              </button>
            );
          })}
        </div>
      </div>

      {/* Voice Settings Card */}
      <div className="p-6 rounded-2xl glass-panel border border-surface-border space-y-5">
        <h3 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
          <Volume2 className="w-4 h-4 text-accent" />
          Voice Synthesis Configuration
        </h3>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {/* Voice Selector */}
          <div>
            <label className="text-xs text-text-secondary block mb-1.5 font-medium">
              Speech Synthesis Voice ({voices.length} detected)
            </label>
            <select
              value={selectedVoice}
              onChange={(e) => onSelectVoice(e.target.value)}
              className="w-full h-10 px-3 rounded-xl bg-surface-elevated border border-surface-border text-white text-xs focus:outline-none focus:border-primary"
            >
              {voices.map((v) => (
                <option key={v.name} value={v.name}>
                  {v.name} ({v.lang}) {v.default ? '— Default' : ''}
                </option>
              ))}
            </select>
          </div>

          {/* Speech Rate Slider */}
          <div>
            <div className="flex justify-between items-center mb-1.5">
              <label className="text-xs text-text-secondary font-medium">Speech Rate</label>
              <span className="text-xs font-mono text-accent">{speechRate.toFixed(2)}x</span>
            </div>
            <input
              type="range"
              min="0.75"
              max="1.5"
              step="0.05"
              value={speechRate}
              onChange={(e) => onUpdateSpeechRate(parseFloat(e.target.value))}
              className="w-full h-2 rounded-lg bg-surface-elevated appearance-none cursor-pointer accent-accent"
            />
          </div>
        </div>

        {/* Toggles & Test Button */}
        <div className="pt-2 border-t border-surface-border/50 flex flex-wrap items-center justify-between gap-4">
          <label className="flex items-center gap-2 cursor-pointer">
            <input
              type="checkbox"
              checked={autoSpeak}
              onChange={onToggleAutoSpeak}
              className="w-4 h-4 rounded border-surface-border bg-surface-elevated accent-accent cursor-pointer"
            />
            <span className="text-xs text-text-primary">
              Auto-speak AI responses upon receiving replies
            </span>
          </label>

          <button
            onClick={onTestVoice}
            className="px-4 py-2 rounded-xl bg-surface-elevated border border-surface-border hover:border-accent text-accent text-xs font-semibold flex items-center gap-1.5 transition-all shadow-sm"
          >
            <Volume2 className="w-3.5 h-3.5" />
            <span>Test Voice Output</span>
          </button>
        </div>
      </div>

      {/* Database Session Card */}
      <div className="p-6 rounded-2xl glass-panel border border-surface-border space-y-4">
        <h3 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
          <Database className="w-4 h-4 text-primary" />
          Active SQLite Session & Memory
        </h3>

        <p className="text-xs text-text-secondary">
          Conversations and roadmap progress are saved locally in SQLite WAL mode under your unique session ID.
        </p>

        <form onSubmit={handleApplySession} className="flex gap-2">
          <input
            type="text"
            value={sessionInput}
            onChange={(e) => setSessionInput(e.target.value)}
            className="flex-1 h-10 px-3 rounded-xl bg-surface-elevated border border-surface-border font-mono text-xs text-white focus:outline-none focus:border-primary"
            placeholder="Enter session ID..."
          />
          <button
            type="submit"
            className="px-4 py-2 rounded-xl bg-primary hover:bg-primary-hover text-white text-xs font-semibold transition-colors"
          >
            Switch
          </button>
          <button
            type="button"
            onClick={generateNewSession}
            className="px-3 py-2 rounded-xl bg-surface-elevated border border-surface-border hover:text-white text-xs text-text-secondary flex items-center gap-1.5 transition-colors"
            title="Generate new unique session"
          >
            <RefreshCw className="w-3.5 h-3.5" />
            <span className="hidden sm:inline">New ID</span>
          </button>
        </form>

        <div className="flex items-center justify-between pt-2 border-t border-surface-border/50">
          <button
            onClick={copySessionId}
            className="text-xs text-primary hover:underline flex items-center gap-1 font-mono"
          >
            {isCopied ? <Check className="w-3.5 h-3.5 text-accent" /> : null}
            <span>{isCopied ? 'Copied to clipboard' : 'Copy Session ID'}</span>
          </button>

          <button
            onClick={handleClear}
            className="px-3 py-1.5 rounded-lg bg-red-500/10 hover:bg-red-500/20 text-red-400 border border-red-500/20 text-xs font-medium flex items-center gap-1.5 transition-colors"
          >
            <Trash2 className="w-3.5 h-3.5" />
            <span>Clear History</span>
          </button>
        </div>

        {clearedNotice && (
          <div className="p-2.5 rounded-xl bg-emerald-500/10 border border-emerald-500/20 text-emerald-300 text-xs flex items-center gap-2">
            <Check className="w-4 h-4" />
            <span>Conversation history has been cleared for this session.</span>
          </div>
        )}
      </div>

      {/* System Technical Architecture Info */}
      <div className="p-4 rounded-xl bg-surface-elevated/40 border border-surface-border/60 text-xs text-text-secondary flex items-start gap-3">
        <Info className="w-4 h-4 text-accent flex-shrink-0 mt-0.5" />
        <div className="space-y-1">
          <span className="font-semibold text-white">Full-Stack Offline Architecture</span>
          <p className="text-[11px] leading-relaxed text-text-secondary/80">
            CareerVoice AI operates locally with FastAPI, SQLite WAL persistence, rule-based NLP intent classification,
            entity boundary extraction, and browser Web Speech API. 100% private and resilient.
          </p>
        </div>
      </div>
    </div>
  );
};
