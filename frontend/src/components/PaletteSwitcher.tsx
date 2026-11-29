import React, { useState, useEffect, useRef } from 'react';
import { Palette, Check, Sparkles } from 'lucide-react';

export interface ThemeOption {
  id: string;
  name: string;
  tagline: string;
  primary: string;
  accent: string;
  secondary: string;
  bg: string;
}

export const PALETTES: ThemeOption[] = [
  {
    id: 'midnight',
    name: 'Apple Midnight',
    tagline: 'Deep Cobalt & Ice Blue',
    primary: '#38BDF8',
    accent: '#818CF8',
    secondary: '#60A5FA',
    bg: '#060913',
  },
  {
    id: 'emerald',
    name: 'Matrix Emerald',
    tagline: 'Luminous Mint & Forest Jade',
    primary: '#10B981',
    accent: '#34D399',
    secondary: '#2DD4BF',
    bg: '#03100B',
  },
  {
    id: 'ocean',
    name: 'Deep Ocean',
    tagline: 'Electric Cyan & Royal Blue',
    primary: '#72A7FF',
    accent: '#75E0D2',
    secondary: '#9B8CFF',
    bg: '#080B12',
  },
  {
    id: 'violet',
    name: 'Cyber Violet',
    tagline: 'Electric Purple & Pink',
    primary: '#A855F7',
    accent: '#EC4899',
    secondary: '#8B5CF6',
    bg: '#0B0715',
  },
  {
    id: 'rose',
    name: 'Crimson Rose',
    tagline: 'Ruby Coral & Peach',
    primary: '#F43F5E',
    accent: '#FB923C',
    secondary: '#EC4899',
    bg: '#13060B',
  },
  {
    id: 'amber',
    name: 'Solar Amber',
    tagline: 'Warm Honey & Gold',
    primary: '#F59E0B',
    accent: '#F43F5E',
    secondary: '#FB923C',
    bg: '#140905',
  },
  {
    id: 'light',
    name: 'Executive Light',
    tagline: 'Clean Pearl & Sapphire',
    primary: '#2563EB',
    accent: '#0D9488',
    secondary: '#7C3AED',
    bg: '#F8FAFC',
  },
];

interface PaletteSwitcherProps {
  currentTheme: string;
  onThemeChange: (themeId: string) => void;
  className?: string;
}

export function PaletteSwitcher({ currentTheme, onThemeChange, className = '' }: PaletteSwitcherProps) {
  const [isOpen, setIsOpen] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  // Close when clicking outside
  useEffect(() => {
    const handleClickOutside = (e: MouseEvent) => {
      if (containerRef.current && !containerRef.current.contains(e.target as Node)) {
        setIsOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const activePal = PALETTES.find((p) => p.id === currentTheme) || PALETTES[0];

  return (
    <div className={`relative inline-block ${className}`} ref={containerRef}>
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="flex items-center gap-2 px-3 py-1.5 rounded-lg glass-panel hover:border-primary transition-all text-xs font-medium text-text-primary group shadow-sm"
        title="Change UI Color Palette"
      >
        <div className="flex items-center -space-x-1">
          <span className="w-3 h-3 rounded-full border border-white/20 shadow-sm" style={{ backgroundColor: activePal.primary }} />
          <span className="w-3 h-3 rounded-full border border-white/20 shadow-sm" style={{ backgroundColor: activePal.accent }} />
        </div>
        <span className="hidden sm:inline font-medium">{activePal.name}</span>
        <Palette className="w-3.5 h-3.5 text-text-secondary group-hover:text-primary transition-colors ml-0.5" />
      </button>

      {isOpen && (
        <div className="absolute right-0 mt-2 w-64 rounded-xl glass-panel-elevated p-2 shadow-2xl z-50 border border-surface-border animate-in fade-in zoom-in-95 duration-150">
          <div className="px-2 py-1.5 mb-1 flex items-center justify-between border-b border-white/5">
            <span className="text-[11px] font-semibold uppercase tracking-wider text-text-secondary flex items-center gap-1.5">
              <Sparkles className="w-3 h-3 text-primary" />
              Theme Palettes
            </span>
            <span className="text-[10px] text-text-muted">{PALETTES.length} Styles</span>
          </div>

          <div className="space-y-1">
            {PALETTES.map((pal) => {
              const isSelected = pal.id === currentTheme;
              return (
                <button
                  key={pal.id}
                  onClick={() => {
                    onThemeChange(pal.id);
                    setIsOpen(false);
                  }}
                  className={`w-full flex items-center justify-between p-2 rounded-lg text-left transition-all ${
                    isSelected
                      ? 'bg-primary/15 border border-primary/40 text-white font-medium'
                      : 'hover:bg-white/5 text-text-secondary hover:text-white border border-transparent'
                  }`}
                >
                  <div className="flex items-center gap-2.5">
                    <div className="flex items-center -space-x-1.5 flex-shrink-0">
                      <span
                        className="w-4 h-4 rounded-full border border-black/40 shadow-sm"
                        style={{ backgroundColor: pal.primary }}
                      />
                      <span
                        className="w-4 h-4 rounded-full border border-black/40 shadow-sm"
                        style={{ backgroundColor: pal.accent }}
                      />
                    </div>
                    <div>
                      <div className="text-xs font-semibold leading-tight">{pal.name}</div>
                      <div className="text-[10px] text-text-muted leading-tight">{pal.tagline}</div>
                    </div>
                  </div>
                  {isSelected && <Check className="w-3.5 h-3.5 text-primary flex-shrink-0" />}
                </button>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}
