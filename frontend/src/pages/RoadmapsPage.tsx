import React, { useState, useEffect } from 'react';
import {
  Map,
  CheckCircle2,
  Circle,
  Clock,
  Sparkles,
  ArrowRight,
  Filter,
} from 'lucide-react';
import { Career, RoadmapPhase, api } from '../api';

interface RoadmapsPageProps {
  initialCareer?: string;
  sessionId: string;
  onAskCounselor: (question: string) => void;
}

export const RoadmapsPage: React.FC<RoadmapsPageProps> = ({
  initialCareer = 'AI Engineer',
  sessionId,
  onAskCounselor,
}) => {
  const [careers, setCareers] = useState<Career[]>([]);
  const [selectedCareerName, setSelectedCareerName] = useState<string>(initialCareer);
  const [selectedLevel, setSelectedLevel] = useState<string>('all');
  const [roadmap, setRoadmap] = useState<RoadmapPhase[]>([]);
  const [completedSteps, setCompletedSteps] = useState<string[]>([]);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  // Load career catalog list
  useEffect(() => {
    api.careers().then((res) => {
      setCareers(res.careers || []);
      if (!selectedCareerName && res.careers?.length > 0) {
        setSelectedCareerName(res.careers[0].name);
      }
    });
  }, []);

  // Update selectedCareerName if initialCareer prop changes
  useEffect(() => {
    if (initialCareer) {
      setSelectedCareerName(initialCareer);
    }
  }, [initialCareer]);

  // Load roadmap data & user completed steps from SQLite
  useEffect(() => {
    if (!selectedCareerName) return;

    setIsLoading(true);
    Promise.all([
      api.roadmap(selectedCareerName, selectedLevel),
      api.roadmapProgress(sessionId, selectedCareerName),
    ])
      .then(([roadmapRes, progressRes]) => {
        setRoadmap(roadmapRes.roadmap || []);
        setCompletedSteps(progressRes.completed_steps || []);
      })
      .catch((err) => {
        console.error('Error fetching roadmap:', err);
      })
      .finally(() => {
        setIsLoading(false);
      });
  }, [selectedCareerName, selectedLevel, sessionId]);

  // Toggle checklist step completion and persist to SQLite
  const handleToggleStep = async (stepKey: string) => {
    const updated = completedSteps.includes(stepKey)
      ? completedSteps.filter((s) => s !== stepKey)
      : [...completedSteps, stepKey];

    setCompletedSteps(updated);
    try {
      await api.saveRoadmapProgress(sessionId, selectedCareerName, updated);
    } catch (err) {
      console.error('Failed to save roadmap progress:', err);
    }
  };

  const totalSteps = roadmap.length;
  const completedCount = roadmap.filter((p) => completedSteps.includes(`${p.phase}-${p.title}`)).length;
  const progressPercent = totalSteps > 0 ? Math.round((completedCount / totalSteps) * 100) : 0;

  return (
    <div className="p-4 md:p-8 max-w-5xl mx-auto space-y-6 animate-fadeIn">
      {/* Top Banner & Selectors */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-surface border border-surface-border">
        <div>
          <div className="flex items-center gap-2 text-xs font-mono text-primary-light">
            <Map className="w-4 h-4 text-primary" />
            <span>PROGRESSIVE LEARNING ROADMAP</span>
          </div>
          <h2 className="text-xl md:text-2xl font-bold text-white mt-1">
            {selectedCareerName} Architecture Path
          </h2>
          <p className="text-xs text-text-secondary mt-1">
            Complete sequential phases from foundations to advanced deployment. Progress is saved to your session.
          </p>
        </div>

        {/* Dropdown selectors */}
        <div className="flex flex-col sm:flex-row gap-2.5">
          <select
            value={selectedCareerName}
            onChange={(e) => setSelectedCareerName(e.target.value)}
            className="h-10 px-3 rounded-xl bg-surface-elevated border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
          >
            {careers.map((c) => (
              <option key={c.id || c.name} value={c.name}>
                {c.name}
              </option>
            ))}
          </select>

          <select
            value={selectedLevel}
            onChange={(e) => setSelectedLevel(e.target.value)}
            className="h-10 px-3 rounded-xl bg-surface-elevated border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
          >
            <option value="all">All Levels</option>
            <option value="Beginner">Beginner Only</option>
            <option value="Intermediate">Intermediate Only</option>
            <option value="Advanced">Advanced Only</option>
          </select>
        </div>
      </div>

      {/* Progress Bar Card */}
      <div className="p-4 rounded-xl bg-surface-elevated/70 border border-surface-border flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div className="flex-1 space-y-1.5">
          <div className="flex items-center justify-between text-xs">
            <span className="text-text-secondary font-medium">Your Roadmap Mastery</span>
            <span className="font-mono text-primary font-bold">{progressPercent}% Completed</span>
          </div>
          <div className="w-full h-2 rounded-full bg-surface-border overflow-hidden">
            <div
              className="h-full bg-gradient-to-r from-primary to-accent transition-all duration-500 rounded-full"
              style={{ width: `${progressPercent}%` }}
            />
          </div>
        </div>
        <div className="text-xs text-text-secondary/80 whitespace-nowrap pl-2">
          {completedCount} of {totalSteps} phases checked
        </div>
      </div>

      {/* Roadmap Phase Timeline */}
      {isLoading ? (
        <div className="py-20 text-center text-xs text-text-secondary">
          Loading roadmap stages...
        </div>
      ) : (
        <div className="space-y-4 relative before:absolute before:inset-0 before:left-5 before:w-0.5 before:bg-surface-border before:hidden md:before:block">
          {roadmap.map((phase, idx) => {
            const stepKey = `${phase.phase}-${phase.title}`;
            const isCompleted = completedSteps.includes(stepKey);

            return (
              <div
                key={idx}
                className={`relative flex items-start gap-4 p-5 rounded-2xl border transition-all duration-200 ${
                  isCompleted
                    ? 'bg-surface-elevated/40 border-primary/30 shadow-sm'
                    : 'bg-surface border-surface-border hover:border-surface-border/80'
                }`}
              >
                {/* Checkbox Button */}
                <button
                  onClick={() => handleToggleStep(stepKey)}
                  className={`mt-0.5 p-1 rounded-lg transition-colors flex-shrink-0 ${
                    isCompleted ? 'text-accent' : 'text-text-secondary hover:text-white'
                  }`}
                  title={isCompleted ? 'Mark incomplete' : 'Mark phase complete'}
                >
                  {isCompleted ? (
                    <CheckCircle2 className="w-5 h-5 fill-accent/20" />
                  ) : (
                    <Circle className="w-5 h-5" />
                  )}
                </button>

                {/* Content */}
                <div className="flex-1 space-y-2">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex items-center gap-2">
                      <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-white/5 text-text-secondary border border-white/5 font-semibold">
                        {phase.phase}
                      </span>
                      <span
                        className={`text-[10px] font-mono px-2 py-0.5 rounded-full font-medium ${
                          phase.level === 'Beginner'
                            ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20'
                            : phase.level === 'Intermediate'
                            ? 'bg-primary/10 text-primary-light border border-primary/20'
                            : 'bg-secondary/10 text-secondary border border-secondary/20'
                        }`}
                      >
                        {phase.level}
                      </span>
                    </div>

                    <div className="flex items-center gap-1 text-[11px] font-mono text-text-secondary">
                      <Clock className="w-3.5 h-3.5" />
                      <span>{phase.duration}</span>
                    </div>
                  </div>

                  <h3 className={`text-base font-bold tracking-tight ${isCompleted ? 'text-white line-through opacity-80' : 'text-white'}`}>
                    {phase.title}
                  </h3>

                  <p className="text-xs text-text-secondary leading-relaxed">
                    {phase.description}
                  </p>

                  <div className="pt-2 flex items-center gap-3">
                    <button
                      onClick={() =>
                        onAskCounselor(
                          `Can you give me detailed study resources and projects for ${phase.phase}: ${phase.title} in ${selectedCareerName}?`
                        )
                      }
                      className="text-[11px] text-primary hover:text-primary-light font-medium flex items-center gap-1 transition-colors"
                    >
                      <Sparkles className="w-3 h-3 text-accent" />
                      <span>Get study plan for this stage</span>
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
