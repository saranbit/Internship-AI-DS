import React from 'react';
import {
  LayoutDashboard,
  MessageSquare,
  Compass,
  Map,
  Sparkles,
  Layers,
  FileText,
  Briefcase,
  Settings,
  PlusCircle,
  ChevronLeft,
  ChevronRight,
  Shield,
  Volume2,
  BookOpen,
} from 'lucide-react';

import { User as UserType } from '../api';

export type NavTab =
  | 'dashboard'
  | 'counselor'
  | 'explorer'
  | 'roadmaps'
  | 'courses'
  | 'recommendations'
  | 'skill-gap'
  | 'resume'
  | 'interview'
  | 'settings';

interface SidebarProps {
  currentTab: NavTab;
  onSelectTab: (tab: NavTab) => void;
  onNewChat: () => void;
  collapsed: boolean;
  onToggleCollapse: () => void;
  sessionId: string;
  currentUser?: UserType | null;
  onOpenAuth?: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({
  currentTab,
  onSelectTab,
  onNewChat,
  collapsed,
  onToggleCollapse,
  sessionId,
  currentUser,
  onOpenAuth,
}) => {
  const navItems = [
    { id: 'dashboard' as NavTab, label: 'Dashboard', icon: LayoutDashboard, badge: null },
    { id: 'counselor' as NavTab, label: 'AI Counselor', icon: MessageSquare, badge: 'Voice' },
    { id: 'explorer' as NavTab, label: 'Career Explorer', icon: Compass, badge: '25+' },
    { id: 'roadmaps' as NavTab, label: 'Career Roadmaps', icon: Map, badge: null },
    { id: 'courses' as NavTab, label: 'Study Hub & Courses', icon: BookOpen, badge: 'RAG' },
    { id: 'recommendations' as NavTab, label: 'Recommendations', icon: Sparkles, badge: 'Smart' },
    { id: 'skill-gap' as NavTab, label: 'Skill Gap Analysis', icon: Layers, badge: null },
    { id: 'resume' as NavTab, label: 'Resume Assistant', icon: FileText, badge: 'ATS' },
    { id: 'interview' as NavTab, label: 'Interview Lab', icon: Briefcase, badge: 'Practice' },
    { id: 'settings' as NavTab, label: 'Settings', icon: Settings, badge: null },
  ];

  return (
    <aside
      className={`fixed top-0 bottom-0 left-0 z-40 flex flex-col bg-surface border-r border-surface-border transition-all duration-300 ${
        collapsed ? 'w-20' : 'w-64'
      }`}
    >
      {/* Brand Header */}
      <div className="h-16 flex items-center justify-between px-4 border-b border-surface-border">
        {!collapsed ? (
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-primary via-secondary to-accent p-0.5 flex items-center justify-center shadow-glow-primary">
              <div className="w-full h-full bg-background rounded-[10px] flex items-center justify-center">
                <Volume2 className="w-5 h-5 text-primary" />
              </div>
            </div>
            <div>
              <div className="font-bold text-sm tracking-tight text-white flex items-center gap-1.5">
                CareerVoice <span className="text-[10px] font-mono px-1.5 py-0.2 rounded bg-primary/20 text-primary-light">AI</span>
              </div>
              <div className="text-[10px] text-text-secondary truncate max-w-[140px]">
                Discover Your Future
              </div>
            </div>
          </div>
        ) : (
          <div className="mx-auto">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-primary to-accent p-0.5 flex items-center justify-center">
              <div className="w-full h-full bg-background rounded-[10px] flex items-center justify-center">
                <Volume2 className="w-5 h-5 text-primary" />
              </div>
            </div>
          </div>
        )}

        <button
          onClick={onToggleCollapse}
          className="p-1.5 rounded-lg text-text-secondary hover:text-white hover:bg-surface-elevated transition-colors"
          title={collapsed ? 'Expand Sidebar' : 'Collapse Sidebar'}
        >
          {collapsed ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
        </button>
      </div>

      {/* New Conversation CTA */}
      <div className="p-3">
        <button
          onClick={onNewChat}
          className={`w-full flex items-center justify-center gap-2 py-2.5 rounded-xl font-medium text-xs transition-all duration-200 ${
            collapsed
              ? 'bg-primary/20 text-primary-light hover:bg-primary/30'
              : 'bg-gradient-to-r from-primary to-primary-dark text-white hover:opacity-95 shadow-glow-primary'
          }`}
          title="Start fresh conversation"
        >
          <PlusCircle className="w-4 h-4" />
          {!collapsed && <span>New Conversation</span>}
        </button>
      </div>

      {/* Navigation Links */}
      <nav className="flex-1 px-3 py-2 space-y-1 overflow-y-auto">
        {navItems.map((item) => {
          const Icon = item.icon;
          const isActive = currentTab === item.id;
          return (
            <button
              key={item.id}
              onClick={() => onSelectTab(item.id)}
              className={`w-full flex items-center gap-3 px-3 py-2 rounded-xl text-xs font-medium transition-all ${
                isActive
                  ? 'bg-surface-elevated text-primary border border-primary/30 shadow-sm font-semibold'
                  : 'text-text-secondary hover:text-white hover:bg-surface-hover'
              }`}
              title={collapsed ? item.label : undefined}
            >
              <Icon className={`w-4 h-4 flex-shrink-0 ${isActive ? 'text-primary' : 'text-text-secondary'}`} />
              {!collapsed && (
                <div className="flex-1 flex items-center justify-between text-left">
                  <span>{item.label}</span>
                  {item.badge && (
                    <span
                      className={`text-[9px] px-1.5 py-0.5 rounded-full font-mono font-semibold ${
                        isActive ? 'bg-primary/20 text-primary-light' : 'bg-white/5 text-text-secondary'
                      }`}
                    >
                      {item.badge}
                    </span>
                  )}
                </div>
              )}
            </button>
          );
        })}
      </nav>

      {/* Footer Profile & Session Info */}
      <div className="p-3 border-t border-surface-border space-y-2">
        {onOpenAuth && (
          <button
            onClick={onOpenAuth}
            className="w-full p-2 rounded-xl bg-surface hover:bg-surface-elevated border border-surface-border flex items-center gap-2.5 transition-all text-left group"
            title="Manage Account / Sign In"
          >
            <div className="w-7 h-7 rounded-full bg-primary/20 text-primary font-bold flex items-center justify-center text-xs shrink-0 group-hover:scale-105 transition-transform">
              {currentUser ? currentUser.name.charAt(0).toUpperCase() : 'G'}
            </div>
            {!collapsed && (
              <div className="flex-1 truncate">
                <p className="text-xs font-semibold text-white truncate">
                  {currentUser ? currentUser.name : 'Guest Explorer'}
                </p>
                <p className="text-[10px] text-accent">
                  {currentUser && !currentUser.is_guest ? 'Active Account' : 'Click to Sign In'}
                </p>
              </div>
            )}
          </button>
        )}

        {!collapsed ? (
          <div className="p-2.5 rounded-xl bg-surface-elevated/70 border border-surface-border text-xs">
            <div className="flex items-center justify-between mb-1">
              <span className="text-[10px] text-text-secondary font-mono">SESSION</span>
              <span className="w-2 h-2 rounded-full bg-emerald-400" />
            </div>
            <div className="font-mono text-[11px] text-text-primary truncate" title={sessionId}>
              {sessionId}
            </div>
            <div className="mt-2 pt-2 border-t border-surface-border/50 flex items-center gap-1.5 text-[10px] text-accent">
              <Shield className="w-3 h-3" />
              <span>Offline SQLite Memory</span>
            </div>
          </div>
        ) : (
          <div className="flex justify-center" title={`Session: ${sessionId}`}>
            <span className="w-2.5 h-2.5 rounded-full bg-emerald-400" />
          </div>
        )}
      </div>
    </aside>
  );
};
