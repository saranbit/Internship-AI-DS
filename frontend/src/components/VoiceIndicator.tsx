import React from 'react';
import { Mic, Volume2, AlertCircle, Sparkles } from 'lucide-react';

interface VoiceIndicatorProps {
  isListening: boolean;
  isSpeaking: boolean;
  error?: string | null;
  onToggleListen?: () => void;
  onStopSpeak?: () => void;
}

export const VoiceIndicator: React.FC<VoiceIndicatorProps> = ({
  isListening,
  isSpeaking,
  error,
  onToggleListen,
  onStopSpeak,
}) => {
  return (
    <div className="flex items-center gap-2.5">
      {/* Listening State with 3D Holographic Indicator */}
      {isListening && (
        <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-accent/15 border border-accent/40 text-accent text-xs shadow-lg shadow-accent/20">
          <div className="relative w-4 h-4 flex items-center justify-center">
            <span className="absolute inset-0 rounded-full bg-accent/40 animate-ping" />
            <span className="w-2.5 h-2.5 rounded-full orb-3d" style={{ background: 'var(--accent)' }} />
          </div>
          <div className="flex items-center gap-0.5">
            <span className="w-1 h-3 bg-accent rounded-full soundwave-bar" />
            <span className="w-1 h-4 bg-accent rounded-full soundwave-bar" />
            <span className="w-1 h-2 bg-accent rounded-full soundwave-bar" />
            <span className="w-1 h-3.5 bg-accent rounded-full soundwave-bar" />
          </div>
          <span className="font-semibold tracking-wide">Listening...</span>
          {onToggleListen && (
            <button
              onClick={onToggleListen}
              className="ml-1 text-[10px] uppercase font-bold tracking-wider px-1.5 py-0.5 rounded bg-accent/20 hover:bg-accent text-white transition-colors"
              title="Click to stop listening"
            >
              Stop
            </button>
          )}
        </div>
      )}

      {/* Speaking State with 3D Orb Pulsing */}
      {isSpeaking && (
        <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-primary/15 border border-primary/40 text-primary-light text-xs shadow-lg shadow-primary/20">
          <div className="relative w-4 h-4 flex items-center justify-center">
            <span className="absolute inset-0 rounded-full bg-primary/40 animate-ping" />
            <Volume2 className="w-3.5 h-3.5 text-primary animate-pulse" />
          </div>
          <span className="font-semibold tracking-wide">AI Speaking...</span>
          {onStopSpeak && (
            <button
              onClick={onStopSpeak}
              className="ml-1 text-[10px] uppercase font-bold tracking-wider px-1.5 py-0.5 rounded bg-primary/20 hover:bg-primary text-white transition-colors"
              title="Stop voice playback"
            >
              Mute
            </button>
          )}
        </div>
      )}

      {/* Mic Error Banner */}
      {error && (
        <div className="flex items-center gap-1.5 px-3 py-1 rounded-full bg-red-500/15 border border-red-500/30 text-red-300 text-xs">
          <AlertCircle className="w-3.5 h-3.5 flex-shrink-0" />
          <span className="truncate max-w-[200px]" title={error}>
            {error}
          </span>
        </div>
      )}

      {/* Ready / Idle 3D Indicator */}
      {!isListening && !isSpeaking && !error && (
        <div className="hidden sm:flex items-center gap-2 px-2.5 py-1 rounded-full glass-panel text-[11px] text-text-secondary border-surface-border">
          <div className="relative w-2.5 h-2.5">
            <span className="absolute inset-0 rounded-full bg-emerald-400/30 animate-ping" />
            <span className="block w-2.5 h-2.5 rounded-full bg-emerald-400 shadow-[0_0_8px_rgba(52,211,153,0.8)]" />
          </div>
          <span className="font-medium">Voice Active</span>
        </div>
      )}
    </div>
  );
};
