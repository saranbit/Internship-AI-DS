import React from 'react';

export type IconKind =
  | 'ai'
  | 'web'
  | 'cloud'
  | 'cyber'
  | 'data'
  | 'mobile'
  | 'dsa'
  | 'courses'
  | 'palette'
  | 'resume'
  | 'interview'
  | 'roadmap';

interface ThreeDIconProps {
  kind: IconKind | string;
  size?: 'sm' | 'md' | 'lg' | 'xl';
  className?: string;
}

export function ThreeDIcon({ kind, size = 'md', className = '' }: ThreeDIconProps) {
  const sizeMap = {
    sm: 'w-8 h-8',
    md: 'w-12 h-12',
    lg: 'w-16 h-16',
    xl: 'w-20 h-20',
  };

  const currentSize = sizeMap[size] || sizeMap.md;

  // Normalized kind
  const k = kind.toLowerCase();

  if (k.includes('ai') || k.includes('intelligence') || k.includes('machine learning')) {
    return (
      <div className={`relative ${currentSize} flex items-center justify-center ${className}`}>
        <svg viewBox="0 0 64 64" fill="none" className="w-full h-full drop-shadow-[0_8px_16px_var(--primary-glow)]">
          <defs>
            <radialGradient id="sphereGrad" cx="35%" cy="30%" r="70%">
              <stop offset="0%" stopColor="#FFFFFF" />
              <stop offset="25%" stopColor="var(--primary-light)" />
              <stop offset="60%" stopColor="var(--primary)" />
              <stop offset="90%" stopColor="var(--primary-dark)" />
              <stop offset="100%" stopColor="#030712" />
            </radialGradient>
            <linearGradient id="orbitGrad" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="var(--accent)" />
              <stop offset="100%" stopColor="var(--primary)" />
            </linearGradient>
          </defs>
          {/* Orbital rings with 3D tilt */}
          <ellipse cx="32" cy="32" rx="26" ry="10" stroke="url(#orbitGrad)" strokeWidth="2.5" transform="rotate(-30 32 32)" strokeDasharray="6 3" opacity="0.8" />
          <ellipse cx="32" cy="32" rx="26" ry="10" stroke="url(#orbitGrad)" strokeWidth="2" transform="rotate(45 32 32)" opacity="0.6" />
          {/* Main 3D Sphere */}
          <circle cx="32" cy="32" r="16" fill="url(#sphereGrad)" />
          {/* Glowing synaptic satellites */}
          <circle cx="48" cy="22" r="3.5" fill="var(--accent)" className="animate-pulse" />
          <circle cx="16" cy="42" r="3" fill="var(--secondary)" />
        </svg>
      </div>
    );
  }

  if (k.includes('web') || k.includes('frontend') || k.includes('full stack')) {
    return (
      <div className={`relative ${currentSize} flex items-center justify-center ${className}`}>
        <svg viewBox="0 0 64 64" fill="none" className="w-full h-full drop-shadow-[0_8px_16px_var(--primary-glow)]">
          <defs>
            <linearGradient id="plateFront" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="var(--primary-light)" />
              <stop offset="100%" stopColor="var(--primary-dark)" />
            </linearGradient>
            <linearGradient id="plateBack" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="var(--surface-elevated)" />
              <stop offset="100%" stopColor="var(--surface)" />
            </linearGradient>
          </defs>
          {/* Back 3D Plate */}
          <rect x="14" y="10" width="38" height="28" rx="6" fill="url(#plateBack)" stroke="var(--border-subtle)" strokeWidth="1.5" transform="skewY(-4)" />
          {/* Front 3D Plate with glass depth */}
          <rect x="10" y="22" width="44" height="30" rx="7" fill="url(#plateFront)" fillOpacity="0.9" stroke="rgba(255,255,255,0.3)" strokeWidth="1.5" transform="skewY(-4)" />
          {/* Code brackets on front plate */}
          <path d="M22 37L18 41L22 45" stroke="#FFFFFF" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
          <path d="M42 37L46 41L42 45" stroke="#FFFFFF" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
          <path d="M34 35L30 47" stroke="var(--accent)" strokeWidth="2.5" strokeLinecap="round" />
        </svg>
      </div>
    );
  }

  if (k.includes('cloud') || k.includes('devops')) {
    return (
      <div className={`relative ${currentSize} flex items-center justify-center ${className}`}>
        <svg viewBox="0 0 64 64" fill="none" className="w-full h-full drop-shadow-[0_8px_16px_var(--accent-glow)]">
          <defs>
            <radialGradient id="cloudGrad" cx="30%" cy="30%" r="70%">
              <stop offset="0%" stopColor="#FFFFFF" />
              <stop offset="35%" stopColor="var(--accent-light)" />
              <stop offset="75%" stopColor="var(--accent)" />
              <stop offset="100%" stopColor="var(--primary-dark)" />
            </radialGradient>
          </defs>
          {/* 3D Volumetric Cloud Puff */}
          <path
            d="M20 44C15.5817 44 12 40.4183 12 36C12 31.8485 15.1593 28.4344 19.2096 28.0435C20.6974 20.9856 26.9697 16 34.5 16C43.0604 16 50 22.9396 50 31.5C50 32.3259 49.9355 33.1368 49.8115 33.9275C51.7226 35.1537 53 37.2844 53 39.7C53 43.1794 50.1794 46 46.7 46H20Z"
            fill="url(#cloudGrad)"
          />
          {/* Base shadow plate */}
          <ellipse cx="32" cy="52" rx="20" ry="4" fill="rgba(0,0,0,0.4)" filter="blur(2px)" />
        </svg>
      </div>
    );
  }

  if (k.includes('cyber') || k.includes('security')) {
    return (
      <div className={`relative ${currentSize} flex items-center justify-center ${className}`}>
        <svg viewBox="0 0 64 64" fill="none" className="w-full h-full drop-shadow-[0_8px_16px_var(--primary-glow)]">
          <defs>
            <linearGradient id="shieldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="var(--primary-light)" />
              <stop offset="50%" stopColor="var(--primary)" />
              <stop offset="100%" stopColor="#0B132B" />
            </linearGradient>
          </defs>
          <path
            d="M32 10L48 16V30C48 41.5 41.2 51.2 32 54C22.8 51.2 16 41.5 16 30V16L32 10Z"
            fill="url(#shieldGrad)"
            stroke="rgba(255,255,255,0.4)"
            strokeWidth="1.5"
          />
          {/* Keyhole/Padlock emblem */}
          <circle cx="32" cy="30" r="5" fill="#FFFFFF" />
          <path d="M30 33H34L35 40H29L30 33Z" fill="#FFFFFF" />
        </svg>
      </div>
    );
  }

  if (k.includes('courses') || k.includes('study') || k.includes('education')) {
    return (
      <div className={`relative ${currentSize} flex items-center justify-center ${className}`}>
        <svg viewBox="0 0 64 64" fill="none" className="w-full h-full drop-shadow-[0_8px_16px_var(--accent-glow)]">
          <defs>
            <linearGradient id="gradCap" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="var(--accent-light)" />
              <stop offset="100%" stopColor="var(--primary)" />
            </linearGradient>
          </defs>
          {/* 3D Mortarboard / Graduation Cap */}
          <polygon points="32,14 56,25 32,36 8,25" fill="url(#gradCap)" stroke="rgba(255,255,255,0.4)" strokeWidth="1.5" />
          <polygon points="32,36 50,28 50,38 32,47 14,38 14,28" fill="var(--primary-dark)" opacity="0.9" />
          {/* Tassel */}
          <path d="M50 28V42" stroke="var(--secondary)" strokeWidth="2.5" strokeLinecap="round" />
          <circle cx="50" cy="44" r="2" fill="var(--secondary)" />
        </svg>
      </div>
    );
  }

  if (k.includes('dsa') || k.includes('algorithm') || k.includes('data structures')) {
    return (
      <div className={`relative ${currentSize} flex items-center justify-center ${className}`}>
        <svg viewBox="0 0 64 64" fill="none" className="w-full h-full drop-shadow-[0_8px_16px_var(--primary-glow)]">
          <defs>
            <linearGradient id="cubeTop" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="var(--primary-light)" />
              <stop offset="100%" stopColor="var(--primary)" />
            </linearGradient>
            <linearGradient id="cubeLeft" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stopColor="var(--primary)" />
              <stop offset="100%" stopColor="var(--primary-dark)" />
            </linearGradient>
            <linearGradient id="cubeRight" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stopColor="var(--accent)" />
              <stop offset="100%" stopColor="var(--primary-dark)" />
            </linearGradient>
          </defs>
          {/* Isometric Cube */}
          <polygon points="32,10 52,22 32,34 12,22" fill="url(#cubeTop)" />
          <polygon points="12,22 32,34 32,54 12,42" fill="url(#cubeLeft)" />
          <polygon points="32,34 52,22 52,42 32,54" fill="url(#cubeRight)" />
        </svg>
      </div>
    );
  }

  // Fallback 3D Geometric Emblem
  return (
    <div className={`relative ${currentSize} flex items-center justify-center ${className}`}>
      <svg viewBox="0 0 64 64" fill="none" className="w-full h-full drop-shadow-[0_8px_16px_var(--primary-glow)]">
        <defs>
          <radialGradient id="defaultSphere" cx="35%" cy="30%" r="70%">
            <stop offset="0%" stopColor="#FFFFFF" />
            <stop offset="40%" stopColor="var(--primary)" />
            <stop offset="100%" stopColor="var(--primary-dark)" />
          </radialGradient>
        </defs>
        <circle cx="32" cy="32" r="22" fill="url(#defaultSphere)" />
        <circle cx="32" cy="32" r="14" stroke="rgba(255,255,255,0.4)" strokeWidth="2" strokeDasharray="4 2" />
      </svg>
    </div>
  );
}
