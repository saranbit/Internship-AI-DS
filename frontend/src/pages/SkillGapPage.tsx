import React, { useState, useEffect } from 'react';
import {
  Layers,
  CheckCircle2,
  AlertTriangle,
  Clock,
  ArrowRight,
  BookOpen,
  Sparkles,
  Plus,
} from 'lucide-react';
import { Career, SkillGapResult, api } from '../api';

interface SkillGapPageProps {
  initialCareer?: string;
  onAskCounselor: (question: string) => void;
  onOpenRoadmap: (careerName: string) => void;
}

export const SkillGapPage: React.FC<SkillGapPageProps> = ({
  initialCareer = 'AI Engineer',
  onAskCounselor,
  onOpenRoadmap,
}) => {
  const [careers, setCareers] = useState<Career[]>([]);
  const [targetCareer, setTargetCareer] = useState<string>(initialCareer);
  const [userSkills, setUserSkills] = useState<string[]>(['Python', 'HTML', 'Java']);
  const [newSkillInput, setNewSkillInput] = useState<string>('');
  const [result, setResult] = useState<SkillGapResult | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState<boolean>(false);

  useEffect(() => {
    api.careers().then((res) => {
      setCareers(res.careers || []);
      if (!targetCareer && res.careers?.length > 0) {
        setTargetCareer(res.careers[0].name);
      }
    });
  }, []);

  useEffect(() => {
    if (initialCareer) {
      setTargetCareer(initialCareer);
    }
  }, [initialCareer]);

  useEffect(() => {
    if (targetCareer) {
      handleAnalyze();
    }
  }, [targetCareer]);

  const handleAddSkill = (e: React.FormEvent) => {
    e.preventDefault();
    if (newSkillInput.trim() && !userSkills.includes(newSkillInput.trim())) {
      const updated = [...userSkills, newSkillInput.trim()];
      setUserSkills(updated);
      setNewSkillInput('');
      triggerAnalysis(targetCareer, updated);
    }
  };

  const handleRemoveSkill = (skill: string) => {
    const updated = userSkills.filter((s) => s !== skill);
    setUserSkills(updated);
    triggerAnalysis(targetCareer, updated);
  };

  const triggerAnalysis = async (career: string, skills: string[]) => {
    setIsAnalyzing(true);
    try {
      const gapRes = await api.skillGap(career, skills);
      setResult(gapRes);
    } catch (err) {
      console.error('Skill gap error:', err);
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handleAnalyze = () => {
    triggerAnalysis(targetCareer, userSkills);
  };

  return (
    <div className="p-4 md:p-8 max-w-5xl mx-auto space-y-6 animate-fadeIn">
      {/* Header */}
      <div className="space-y-1">
        <div className="flex items-center gap-2 text-xs font-mono text-secondary">
          <Layers className="w-4 h-4" />
          <span>DIAGNOSTIC BENCHMARKING</span>
        </div>
        <h2 className="text-xl md:text-2xl font-bold text-white tracking-tight">
          Targeted Skill Gap Analysis
        </h2>
        <p className="text-xs text-text-secondary leading-relaxed max-w-2xl">
          Compare your current technical competencies against industry requirements for any role to receive a prioritized curriculum and portfolio project checklist.
        </p>
      </div>

      {/* Target Role & Current Skills Card */}
      <div className="p-6 rounded-2xl bg-surface border border-surface-border space-y-4">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {/* Target Role Dropdown */}
          <div>
            <label className="text-xs font-bold text-white uppercase tracking-wider block mb-1.5">
              Target Career Role
            </label>
            <select
              value={targetCareer}
              onChange={(e) => setTargetCareer(e.target.value)}
              className="w-full h-10 px-3 rounded-xl bg-surface-elevated border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
            >
              {careers.map((c) => (
                <option key={c.id || c.name} value={c.name}>
                  {c.name} ({c.category})
                </option>
              ))}
            </select>
          </div>

          {/* Add Skills Input */}
          <div>
            <label className="text-xs font-bold text-white uppercase tracking-wider block mb-1.5">
              Add To Your Known Skills
            </label>
            <form onSubmit={handleAddSkill} className="flex gap-2">
              <input
                type="text"
                value={newSkillInput}
                onChange={(e) => setNewSkillInput(e.target.value)}
                placeholder="Type skill & press Enter (e.g. Pandas, Docker)"
                className="flex-1 h-10 px-3 rounded-xl bg-surface-elevated border border-surface-border text-xs text-white placeholder:text-text-secondary/50 focus:outline-none focus:border-primary"
              />
              <button
                type="submit"
                className="h-10 px-3 rounded-xl bg-surface-elevated border border-surface-border hover:bg-white/10 text-xs text-primary flex items-center gap-1"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>Add</span>
              </button>
            </form>
          </div>
        </div>

        {/* Current Skills Chips */}
        <div>
          <span className="text-[10px] font-mono text-text-secondary uppercase font-semibold block mb-2">
            Your Currently Registered Skills ({userSkills.length}):
          </span>
          <div className="flex flex-wrap gap-1.5">
            {userSkills.map((s) => (
              <span
                key={s}
                className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-surface-elevated border border-surface-border text-xs text-text-primary"
              >
                <span>{s}</span>
                <button
                  onClick={() => handleRemoveSkill(s)}
                  className="text-text-secondary hover:text-red-400"
                  title="Remove skill"
                >
                  &times;
                </button>
              </span>
            ))}
          </div>
        </div>
      </div>

      {/* Analysis Output */}
      {result && (
        <div className="space-y-6">
          {/* Match Score Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-surface-elevated via-surface to-background border border-surface-border flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="space-y-1">
              <span className="text-[10px] font-mono text-primary-light uppercase tracking-wider">
                COMPATIBILITY INDEX
              </span>
              <div className="text-2xl md:text-3xl font-extrabold text-white">
                {result.match_percentage}% Match for {result.career}
              </div>
              <div className="flex items-center gap-2 text-xs text-text-secondary pt-1">
                <Clock className="w-3.5 h-3.5 text-accent" />
                <span>Estimated Time to Job-Ready: <strong>{result.estimated_timeline}</strong></span>
              </div>
            </div>

            <div className="flex gap-2">
              <button
                onClick={() => onOpenRoadmap(result.career)}
                className="px-4 py-2 rounded-xl bg-surface-elevated border border-surface-border hover:border-primary text-xs font-medium text-white flex items-center gap-1.5 transition-colors"
              >
                <span>View Full Roadmap</span>
                <ArrowRight className="w-3.5 h-3.5 text-primary" />
              </button>
            </div>
          </div>

          {/* Possessed vs Missing Skills Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Possessed Skills */}
            <div className="p-5 rounded-2xl bg-surface border border-surface-border space-y-3">
              <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                Skills You Already Possess ({result.possessed_skills?.length || 0})
              </h4>
              <div className="flex flex-wrap gap-1.5 text-xs">
                {result.possessed_skills?.map((s, idx) => (
                  <span
                    key={idx}
                    className="px-2.5 py-1 rounded-lg bg-emerald-500/10 text-emerald-300 border border-emerald-500/20"
                  >
                    ✓ {s}
                  </span>
                ))}
                {result.possessed_skills?.length === 0 && (
                  <span className="text-xs text-text-secondary italic">
                    Add foundational skills above to see what overlaps.
                  </span>
                )}
              </div>
            </div>

            {/* Missing Skills */}
            <div className="p-5 rounded-2xl bg-surface border border-surface-border space-y-3">
              <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                <AlertTriangle className="w-4 h-4 text-amber-400" />
                High Priority Skills to Learn Next
              </h4>
              <div className="space-y-1.5 text-xs">
                {result.missing_skills?.slice(0, 5).map((m, idx) => (
                  <div
                    key={idx}
                    className="p-2 rounded-lg bg-surface-elevated flex items-center justify-between border border-surface-border/60"
                  >
                    <span className="font-semibold text-white">{m.skill}</span>
                    <div className="flex items-center gap-2">
                      <span className="text-[10px] text-text-secondary">{m.stage}</span>
                      <span
                        className={`text-[9px] font-mono px-2 py-0.5 rounded-full font-bold ${
                          m.priority === 'High'
                            ? 'bg-red-500/15 text-red-300 border border-red-500/30'
                            : 'bg-amber-500/15 text-amber-300 border border-amber-500/30'
                        }`}
                      >
                        {m.priority}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Staged Learning Action Plan */}
          {result.suggested_learning_plan?.length > 0 && (
            <div className="p-5 rounded-2xl bg-surface border border-surface-border space-y-4">
              <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                <BookOpen className="w-4 h-4 text-primary" />
                Step-by-Step Curriculum to Close the Gap
              </h4>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-3.5 text-xs">
                {result.suggested_learning_plan.map((step, idx) => (
                  <div
                    key={idx}
                    className="p-4 rounded-xl bg-surface-elevated/70 border border-surface-border space-y-2 flex flex-col justify-between"
                  >
                    <div className="space-y-1.5">
                      <span className="text-[10px] font-mono text-primary font-bold">{step.duration}</span>
                      <h5 className="font-bold text-white">{step.step}</h5>
                      <p className="text-[11px] text-text-secondary leading-snug">
                        <strong>Focus:</strong> {step.focus}
                      </p>
                    </div>
                    <p className="text-[10px] text-accent pt-2 border-t border-surface-border/40">
                      Goal: {step.goal}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Recommended Starter Projects */}
          {result.suggested_projects?.length > 0 && (
            <div className="p-5 rounded-2xl bg-surface border border-surface-border space-y-3">
              <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                <Sparkles className="w-4 h-4 text-secondary" />
                Recommended Projects to Prove These Skills
              </h4>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
                {result.suggested_projects.map((p, idx) => (
                  <div
                    key={idx}
                    className="p-3.5 rounded-xl bg-surface-elevated/50 border border-surface-border"
                  >
                    <div className="font-semibold text-white">{p.title}</div>
                    <div className="text-[11px] text-text-secondary mt-1">{p.description}</div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
