import React, { useState } from 'react';
import {
  Sparkles,
  ArrowRight,
  CheckCircle2,
  AlertCircle,
  Briefcase,
  Layers,
  Map,
  Plus,
  X,
} from 'lucide-react';
import { RecommendedCareer, api } from '../api';

interface RecommendationsPageProps {
  onAskCounselor: (question: string) => void;
  onOpenRoadmap: (careerName: string) => void;
}

export const RecommendationsPage: React.FC<RecommendationsPageProps> = ({
  onAskCounselor,
  onOpenRoadmap,
}) => {
  // Questionnaire states
  const [selectedSkills, setSelectedSkills] = useState<string[]>(['Python', 'SQL']);
  const [skillInput, setSkillInput] = useState('');
  const [selectedInterests, setSelectedInterests] = useState<string[]>(['Data', 'Programming']);
  const [education, setEducation] = useState<string>('Bachelor in Computer Science / IT');
  const [workStyle, setWorkStyle] = useState<string>('analytical');
  const [experienceLevel, setExperienceLevel] = useState<string>('Beginner');
  const [careerGoals, setCareerGoals] = useState<string>('Land an entry-level software or data internship');

  const [recommendations, setRecommendations] = useState<RecommendedCareer[]>([]);
  const [isSubmitting, setIsSubmitting] = useState<boolean>(false);
  const [hasCalculated, setHasCalculated] = useState<boolean>(false);

  const presetSkills = [
    'Python', 'JavaScript', 'React', 'Node.js', 'SQL', 'HTML/CSS',
    'Docker', 'Linux', 'Java', 'C++', 'Figma', 'Git', 'Data Structures'
  ];

  const presetInterests = [
    'Artificial Intelligence', 'Data & Analytics', 'Web Development',
    'Cloud Systems', 'Cybersecurity', 'UI/UX Design', 'Mobile Apps', 'Robotics'
  ];

  const toggleSkill = (skill: string) => {
    setSelectedSkills((prev) =>
      prev.includes(skill) ? prev.filter((s) => s !== skill) : [...prev, skill]
    );
  };

  const addCustomSkill = (e: React.FormEvent) => {
    e.preventDefault();
    if (skillInput.trim() && !selectedSkills.includes(skillInput.trim())) {
      setSelectedSkills([...selectedSkills, skillInput.trim()]);
      setSkillInput('');
    }
  };

  const toggleInterest = (interest: string) => {
    setSelectedInterests((prev) =>
      prev.includes(interest) ? prev.filter((i) => i !== interest) : [...prev, interest]
    );
  };

  const handleCompute = async () => {
    setIsSubmitting(true);
    try {
      const res = await api.recommendations({
        skills: selectedSkills,
        interests: selectedInterests,
        education,
        work_style: workStyle,
        career_goals: careerGoals,
        experience_level: experienceLevel,
      });
      setRecommendations(res.recommendations || []);
      setHasCalculated(true);
    } catch (err) {
      console.error('Failed to compute recommendations:', err);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="p-4 md:p-8 max-w-6xl mx-auto space-y-8 animate-fadeIn">
      {/* Header */}
      <div className="space-y-1">
        <div className="flex items-center gap-2 text-xs font-mono text-accent">
          <Sparkles className="w-4 h-4" />
          <span>PERSONALIZED CAREER MATCHING</span>
        </div>
        <h2 className="text-xl md:text-2xl font-bold text-white tracking-tight">
          Intelligent Career Recommendations
        </h2>
        <p className="text-xs text-text-secondary leading-relaxed max-w-2xl">
          Complete the assessment below. Our transparent multi-criteria engine matches your exact skills, interests, and working style against 25+ industry blueprints.
        </p>
      </div>

      {/* Assessment Form Card */}
      <div className="p-6 rounded-2xl bg-surface border border-surface-border space-y-6">
        {/* Step 1: Current Skills */}
        <div className="space-y-2.5">
          <label className="text-xs font-bold text-white uppercase tracking-wider block">
            1. Skills You Already Know or Have Practiced
          </label>
          <div className="flex flex-wrap gap-1.5">
            {presetSkills.map((skill) => {
              const active = selectedSkills.includes(skill);
              return (
                <button
                  key={skill}
                  type="button"
                  onClick={() => toggleSkill(skill)}
                  className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
                    active
                      ? 'bg-primary text-white shadow-glow-primary'
                      : 'bg-surface-elevated border border-surface-border text-text-secondary hover:text-white'
                  }`}
                >
                  {skill}
                </button>
              );
            })}
          </div>

          {/* Add custom skill input */}
          <form onSubmit={addCustomSkill} className="flex gap-2 max-w-sm pt-1">
            <input
              type="text"
              value={skillInput}
              onChange={(e) => setSkillInput(e.target.value)}
              placeholder="Add other skill (e.g. Pandas, Next.js)"
              className="flex-1 h-9 px-3 rounded-lg bg-surface-elevated border border-surface-border text-xs text-white placeholder:text-text-secondary/50 focus:outline-none focus:border-primary"
            />
            <button
              type="submit"
              className="h-9 px-3 rounded-lg bg-surface-elevated border border-surface-border hover:bg-white/10 text-xs text-primary flex items-center gap-1"
            >
              <Plus className="w-3.5 h-3.5" />
              <span>Add</span>
            </button>
          </form>
        </div>

        {/* Step 2: Interests */}
        <div className="space-y-2.5 pt-2 border-t border-surface-border">
          <label className="text-xs font-bold text-white uppercase tracking-wider block">
            2. Fields and Problems That Excite You
          </label>
          <div className="flex flex-wrap gap-1.5">
            {presetInterests.map((interest) => {
              const active = selectedInterests.includes(interest);
              return (
                <button
                  key={interest}
                  type="button"
                  onClick={() => toggleInterest(interest)}
                  className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
                    active
                      ? 'bg-accent text-background font-semibold shadow-glow-accent'
                      : 'bg-surface-elevated border border-surface-border text-text-secondary hover:text-white'
                  }`}
                >
                  {interest}
                </button>
              );
            })}
          </div>
        </div>

        {/* Step 3: Work Style, Experience & Education */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 pt-2 border-t border-surface-border">
          <div>
            <label className="text-xs font-bold text-white uppercase tracking-wider block mb-1.5">
              Preferred Work Style
            </label>
            <select
              value={workStyle}
              onChange={(e) => setWorkStyle(e.target.value)}
              className="w-full h-10 px-3 rounded-lg bg-surface-elevated border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
            >
              <option value="analytical">Analytical (Data, Patterns, Math)</option>
              <option value="builder">Builder (Full-Stack, Coding Apps)</option>
              <option value="creative">Creative (Visual Design, UX, User Empathy)</option>
              <option value="security">Investigator (Cybersecurity, Zero Trust)</option>
            </select>
          </div>

          <div>
            <label className="text-xs font-bold text-white uppercase tracking-wider block mb-1.5">
              Current Experience Level
            </label>
            <select
              value={experienceLevel}
              onChange={(e) => setExperienceLevel(e.target.value)}
              className="w-full h-10 px-3 rounded-lg bg-surface-elevated border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
            >
              <option value="Beginner">Beginner / Student / Fresher</option>
              <option value="Intermediate">Intermediate (1-2 years experience)</option>
              <option value="Transitioning">Career Switcher into Tech</option>
            </select>
          </div>

          <div>
            <label className="text-xs font-bold text-white uppercase tracking-wider block mb-1.5">
              Primary Career Goal
            </label>
            <input
              type="text"
              value={careerGoals}
              onChange={(e) => setCareerGoals(e.target.value)}
              placeholder="e.g. Land first internship"
              className="w-full h-10 px-3 rounded-lg bg-surface-elevated border border-surface-border text-xs text-white placeholder:text-text-secondary/50 focus:outline-none focus:border-primary"
            />
          </div>
        </div>

        {/* Submit Button */}
        <div className="pt-2">
          <button
            onClick={handleCompute}
            disabled={isSubmitting}
            className="w-full sm:w-auto px-6 py-3 rounded-xl bg-gradient-to-r from-primary to-primary-dark text-white font-medium text-xs md:text-sm flex items-center justify-center gap-2 shadow-glow-primary hover:opacity-95 disabled:opacity-50 transition-all"
          >
            <Sparkles className="w-4 h-4 text-accent" />
            <span>{isSubmitting ? 'Evaluating Compatibilities...' : 'Compute Top Recommendations'}</span>
          </button>
        </div>
      </div>

      {/* Results Section */}
      {hasCalculated && (
        <div className="space-y-4 pt-2">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <span>Your Top Recommended Career Matches</span>
            <span className="text-xs font-mono text-primary font-normal">(Top 3 Compatibility Scores)</span>
          </h3>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
            {recommendations.map((rec, index) => (
              <div
                key={rec.career}
                className="relative p-6 rounded-2xl bg-surface border border-surface-border flex flex-col justify-between space-y-4 hover:border-primary/40 transition-all shadow-lg"
              >
                {/* Ranking Badge */}
                <div className="flex items-center justify-between">
                  <span className="text-xs font-mono px-2.5 py-0.5 rounded-full bg-primary/20 text-primary-light font-bold">
                    #{index + 1} Best Fit
                  </span>
                  <div className="text-right">
                    <span className="text-lg font-mono font-bold text-emerald-400">{rec.score}%</span>
                    <span className="text-[10px] text-text-secondary block">Compatibility</span>
                  </div>
                </div>

                <div className="space-y-2">
                  <h4 className="text-lg font-bold text-white">{rec.career}</h4>
                  <span className="text-[11px] font-mono text-accent block">{rec.category}</span>
                  <p className="text-xs text-text-secondary leading-relaxed line-clamp-3">
                    {rec.description}
                  </p>
                </div>

                {/* Why it fits rationale */}
                <div className="p-3 rounded-xl bg-surface-elevated/70 border border-surface-border space-y-1.5 text-xs">
                  <span className="text-[10px] font-mono text-text-secondary uppercase font-semibold block">
                    Why It Fits You:
                  </span>
                  {rec.why_it_fits?.map((reason, i) => (
                    <div key={i} className="flex items-start gap-1.5 text-[11px] text-text-primary">
                      <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 flex-shrink-0 mt-0.5" />
                      <span>{reason}</span>
                    </div>
                  ))}
                </div>

                {/* Skills Gap Summary */}
                <div className="space-y-1.5 text-xs">
                  <span className="text-[10px] font-mono text-text-secondary uppercase font-semibold block">
                    Skills to Focus On Next:
                  </span>
                  <div className="flex flex-wrap gap-1">
                    {rec.skills_to_develop?.map((s, i) => (
                      <span key={i} className="text-[10px] px-2 py-0.5 rounded bg-white/5 text-secondary border border-secondary/20">
                        {s}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Starter Project */}
                {rec.suggested_project && (
                  <div className="p-3 rounded-xl bg-white/[0.02] border border-surface-border text-xs space-y-1">
                    <span className="text-[10px] font-mono text-primary font-semibold block">
                      Recommended Starter Project:
                    </span>
                    <div className="font-semibold text-white text-[11px]">{rec.suggested_project.title}</div>
                    <div className="text-[10px] text-text-secondary">{rec.suggested_project.description}</div>
                  </div>
                )}

                {/* Actions */}
                <div className="pt-2 flex flex-col gap-2">
                  <button
                    onClick={() => onOpenRoadmap(rec.career)}
                    className="w-full py-2 rounded-xl bg-surface-elevated border border-surface-border hover:border-primary text-xs font-medium text-white flex items-center justify-center gap-1.5 transition-colors"
                  >
                    <Map className="w-3.5 h-3.5 text-primary" />
                    <span>View {rec.career} Roadmap</span>
                  </button>
                  <button
                    onClick={() => onAskCounselor(`Tell me more about becoming a ${rec.career} and how to get started.`)}
                    className="w-full py-1.5 text-xs text-text-secondary hover:text-primary transition-colors text-center"
                  >
                    Ask Counselor about this role
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
