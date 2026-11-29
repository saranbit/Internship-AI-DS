import React, { useState, useEffect } from 'react';
import {
  Search,
  Filter,
  ArrowRight,
  Briefcase,
  DollarSign,
  TrendingUp,
  X,
  Sparkles,
  CheckCircle2,
  BookOpen,
  Code2,
  HelpCircle,
  Map,
  Layers,
} from 'lucide-react';
import { Career, api } from '../api';
import { NavTab } from '../components/Sidebar';

interface ExplorerPageProps {
  onSelectTab: (tab: NavTab) => void;
  onAskAboutCareer: (careerName: string) => void;
  onCheckRoadmap: (careerName: string) => void;
  onCheckSkillGap: (careerName: string) => void;
}

export const ExplorerPage: React.FC<ExplorerPageProps> = ({
  onSelectTab,
  onAskAboutCareer,
  onCheckRoadmap,
  onCheckSkillGap,
}) => {
  const [careers, setCareers] = useState<Career[]>([]);
  const [categories, setCategories] = useState<string[]>([]);
  const [selectedCategory, setSelectedCategory] = useState<string>('all');
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [selectedCareer, setSelectedCareer] = useState<Career | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadCatalog();
  }, []);

  const loadCatalog = async () => {
    try {
      setIsLoading(true);
      setError(null);
      const [careersRes, categoriesRes] = await Promise.all([
        api.careers(),
        api.careerCategories(),
      ]);
      setCareers(careersRes.careers || []);
      setCategories(['all', ...(categoriesRes.categories || [])]);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not load career catalog');
    } finally {
      setIsLoading(false);
    }
  };

  // Filter careers locally based on search query and category
  const filteredCareers = careers.filter((c) => {
    const matchesCategory =
      selectedCategory === 'all' ||
      c.category.toLowerCase() === selectedCategory.toLowerCase();

    if (!matchesCategory) return false;

    if (!searchQuery.trim()) return true;

    const q = searchQuery.toLowerCase().trim();
    const nameMatch = c.name.toLowerCase().includes(q);
    const descMatch = c.description.toLowerCase().includes(q);
    const skillsMatch = c.skills?.some((s) => s.toLowerCase().includes(q));
    const toolsMatch = c.tools?.some((t) => t.toLowerCase().includes(q));

    return nameMatch || descMatch || skillsMatch || toolsMatch;
  });

  return (
    <div className="p-4 md:p-8 max-w-7xl mx-auto space-y-6 animate-fadeIn">
      {/* Header & Search */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h2 className="text-xl md:text-2xl font-bold text-white tracking-tight">
            Career Intelligence Catalog
          </h2>
          <p className="text-xs text-text-secondary mt-1">
            Browse {careers.length} structured career blueprints spanning engineering, AI, security, and design.
          </p>
        </div>

        {/* Search Bar */}
        <div className="relative w-full md:w-80">
          <Search className="w-4 h-4 absolute left-3 top-3 text-text-secondary" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search by role, skill, or tool..."
            className="w-full h-10 pl-9 pr-4 rounded-xl bg-surface border border-surface-border text-white text-xs placeholder:text-text-secondary/60 focus:outline-none focus:border-primary transition-all"
          />
          {searchQuery && (
            <button
              onClick={() => setSearchQuery('')}
              className="absolute right-3 top-2.5 text-text-secondary hover:text-white"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>
      </div>

      {/* Category Pills */}
      <div className="flex items-center gap-2 overflow-x-auto pb-1 no-scrollbar">
        {categories.map((cat) => (
          <button
            key={cat}
            onClick={() => setSelectedCategory(cat)}
            className={`px-3 py-1.5 rounded-full text-xs font-medium capitalize whitespace-nowrap transition-all ${
              selectedCategory === cat
                ? 'bg-primary text-white shadow-glow-primary'
                : 'bg-surface border border-surface-border text-text-secondary hover:text-white hover:bg-surface-elevated'
            }`}
          >
            {cat === 'all' ? 'All Roles' : cat}
          </button>
        ))}
      </div>

      {/* Loading & Error States */}
      {isLoading && (
        <div className="py-20 text-center space-y-3">
          <div className="w-8 h-8 rounded-full border-2 border-primary border-t-transparent animate-spin mx-auto" />
          <p className="text-xs text-text-secondary">Loading career database...</p>
        </div>
      )}

      {error && (
        <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-300 text-xs">
          Failed to load careers: {error}
        </div>
      )}

      {/* Career Cards Grid */}
      {!isLoading && !error && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {filteredCareers.map((c) => (
            <div
              key={c.id || c.name}
              className="group p-5 rounded-2xl bg-surface border border-surface-border hover:border-primary/40 hover:bg-surface-elevated flex flex-col justify-between transition-all duration-200"
            >
              <div className="space-y-3">
                <div className="flex items-start justify-between gap-2">
                  <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-primary/10 text-primary-light border border-primary/20">
                    {c.category}
                  </span>
                  <span className="text-[11px] font-mono text-emerald-400 font-medium">
                    {c.salary?.range_inr || 'Competitive'}
                  </span>
                </div>

                <div>
                  <h3 className="text-base font-bold text-white group-hover:text-primary-light transition-colors">
                    {c.name}
                  </h3>
                  <p className="text-xs text-text-secondary mt-1 line-clamp-2 leading-relaxed">
                    {c.description}
                  </p>
                </div>

                {/* Skills tags */}
                <div className="flex flex-wrap gap-1.5 pt-1">
                  {c.skills?.slice(0, 4).map((skill, idx) => (
                    <span
                      key={idx}
                      className="text-[10px] px-2 py-0.5 rounded bg-white/5 text-text-primary border border-white/5"
                    >
                      {skill}
                    </span>
                  ))}
                  {c.skills?.length > 4 && (
                    <span className="text-[10px] px-1.5 py-0.5 text-text-secondary">
                      +{c.skills.length - 4} more
                    </span>
                  )}
                </div>
              </div>

              {/* Card Footer Actions */}
              <div className="mt-4 pt-3 border-t border-surface-border flex items-center justify-between">
                <button
                  onClick={() => setSelectedCareer(c)}
                  className="text-xs text-primary font-medium flex items-center gap-1 group-hover:translate-x-0.5 transition-transform"
                >
                  <span>Full Blueprint</span>
                  <ArrowRight className="w-3.5 h-3.5" />
                </button>

                <div className="flex items-center gap-1.5">
                  <button
                    onClick={() => onCheckRoadmap(c.name)}
                    className="p-1.5 rounded-lg bg-surface-elevated hover:bg-white/10 text-accent transition-colors"
                    title="View Roadmap"
                  >
                    <Map className="w-3.5 h-3.5" />
                  </button>
                  <button
                    onClick={() => onCheckSkillGap(c.name)}
                    className="p-1.5 rounded-lg bg-surface-elevated hover:bg-white/10 text-secondary transition-colors"
                    title="Analyze Skill Gap"
                  >
                    <Layers className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>
            </div>
          ))}

          {filteredCareers.length === 0 && (
            <div className="col-span-full py-16 text-center text-text-secondary text-xs">
              No careers match "{searchQuery}" in category "{selectedCategory}".
            </div>
          )}
        </div>
      )}

      {/* Career Details Modal / Slide-over */}
      {selectedCareer && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-3 md:p-6 bg-black/70 backdrop-blur-sm animate-fadeIn">
          <div className="relative w-full max-w-4xl max-h-[90vh] overflow-y-auto bg-surface-elevated border border-surface-border rounded-2xl shadow-2xl p-6 md:p-8 space-y-6">
            {/* Close button */}
            <button
              onClick={() => setSelectedCareer(null)}
              className="absolute top-4 right-4 p-2 rounded-xl text-text-secondary hover:text-white bg-surface hover:bg-white/10 transition-colors"
            >
              <X className="w-5 h-5" />
            </button>

            {/* Modal Title & Meta */}
            <div className="space-y-2 pr-8">
              <div className="flex flex-wrap items-center gap-2">
                <span className="text-xs font-mono px-2.5 py-0.5 rounded-full bg-primary/15 text-primary-light border border-primary/30">
                  {selectedCareer.category}
                </span>
                <span className="text-xs font-mono text-emerald-400 bg-emerald-500/10 px-2.5 py-0.5 rounded-full border border-emerald-500/20">
                  {selectedCareer.salary?.range_inr} ({selectedCareer.salary?.range_usd})
                </span>
              </div>
              <h2 className="text-2xl font-bold text-white">{selectedCareer.name}</h2>
              <p className="text-xs md:text-sm text-text-secondary leading-relaxed">
                {selectedCareer.description}
              </p>
            </div>

            {/* Quick Action Buttons */}
            <div className="flex flex-wrap items-center gap-2.5 pt-1 border-y border-surface-border py-3">
              <button
                onClick={() => {
                  const name = selectedCareer.name;
                  setSelectedCareer(null);
                  onAskAboutCareer(name);
                }}
                className="px-4 py-2 rounded-xl bg-gradient-to-r from-primary to-primary-dark text-white text-xs font-medium flex items-center gap-1.5 shadow-glow-primary hover:opacity-95"
              >
                <Sparkles className="w-4 h-4" />
                <span>Ask Counselor About {selectedCareer.name}</span>
              </button>
              <button
                onClick={() => {
                  const name = selectedCareer.name;
                  setSelectedCareer(null);
                  onCheckRoadmap(name);
                }}
                className="px-3.5 py-2 rounded-xl bg-surface border border-surface-border text-accent text-xs font-medium flex items-center gap-1.5 hover:bg-surface-elevated"
              >
                <Map className="w-4 h-4" />
                <span>Open Roadmap</span>
              </button>
              <button
                onClick={() => {
                  const name = selectedCareer.name;
                  setSelectedCareer(null);
                  onCheckSkillGap(name);
                }}
                className="px-3.5 py-2 rounded-xl bg-surface border border-surface-border text-secondary text-xs font-medium flex items-center gap-1.5 hover:bg-surface-elevated"
              >
                <Layers className="w-4 h-4" />
                <span>Analyze Skill Gap</span>
              </button>
            </div>

            {/* Content Tabs / Sections */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {/* Responsibilities */}
              <div className="p-4 rounded-xl bg-surface/60 border border-surface-border space-y-2">
                <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                  <Briefcase className="w-4 h-4 text-primary" />
                  Key Responsibilities
                </h4>
                <ul className="space-y-1.5 text-xs text-text-secondary">
                  {selectedCareer.responsibilities?.map((r, i) => (
                    <li key={i} className="flex items-start gap-2">
                      <span className="text-primary mt-1 text-[8px]">•</span>
                      <span>{r}</span>
                    </li>
                  ))}
                </ul>
              </div>

              {/* Staged Technical Skills */}
              <div className="p-4 rounded-xl bg-surface/60 border border-surface-border space-y-3">
                <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                  <Code2 className="w-4 h-4 text-accent" />
                  Technical Stack Progression
                </h4>
                <div className="space-y-2 text-xs">
                  <div>
                    <span className="text-[10px] font-mono text-emerald-400 font-semibold block">BEGINNER:</span>
                    <span className="text-text-secondary">
                      {selectedCareer.technical_skills?.beginner?.join(', ')}
                    </span>
                  </div>
                  <div>
                    <span className="text-[10px] font-mono text-primary font-semibold block">INTERMEDIATE:</span>
                    <span className="text-text-secondary">
                      {selectedCareer.technical_skills?.intermediate?.join(', ')}
                    </span>
                  </div>
                  <div>
                    <span className="text-[10px] font-mono text-secondary font-semibold block">ADVANCED:</span>
                    <span className="text-text-secondary">
                      {selectedCareer.technical_skills?.advanced?.join(', ')}
                    </span>
                  </div>
                </div>
              </div>

              {/* Projects Breakdown */}
              <div className="p-4 rounded-xl bg-surface/60 border border-surface-border space-y-3">
                <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                  <BookOpen className="w-4 h-4 text-secondary" />
                  Curated Hands-On Projects
                </h4>
                <div className="space-y-2 text-xs">
                  {selectedCareer.projects?.intermediate?.map((p, i) => (
                    <div key={i} className="p-2.5 rounded-lg bg-surface-elevated/80 border border-surface-border/60">
                      <div className="font-semibold text-white">{p.title}</div>
                      <div className="text-[11px] text-text-secondary mt-0.5">{p.description}</div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Salary Breakdown & Market Outlook */}
              <div className="p-4 rounded-xl bg-surface/60 border border-surface-border space-y-3">
                <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                  <DollarSign className="w-4 h-4 text-emerald-400" />
                  Compensation & Outlook
                </h4>
                <div className="space-y-2 text-xs text-text-secondary">
                  <div className="flex justify-between border-b border-surface-border pb-1">
                    <span>Entry-Level (0-2 yrs):</span>
                    <span className="text-white font-mono">{selectedCareer.salary?.experience_breakdown?.entry}</span>
                  </div>
                  <div className="flex justify-between border-b border-surface-border pb-1">
                    <span>Mid-Level (2-5 yrs):</span>
                    <span className="text-white font-mono">{selectedCareer.salary?.experience_breakdown?.mid}</span>
                  </div>
                  <div className="flex justify-between border-b border-surface-border pb-1">
                    <span>Senior Level (5+ yrs):</span>
                    <span className="text-white font-mono">{selectedCareer.salary?.experience_breakdown?.senior}</span>
                  </div>
                  <p className="text-[11px] text-text-secondary pt-1 leading-snug">
                    <strong className="text-text-primary">Market Demand:</strong> {selectedCareer.market_outlook}
                  </p>
                  <p className="text-[10px] text-text-secondary/70 italic pt-1">
                    *{selectedCareer.salary?.disclaimer}
                  </p>
                </div>
              </div>
            </div>

            {/* FAQs */}
            {selectedCareer.faqs?.length > 0 && (
              <div className="space-y-2 pt-2 border-t border-surface-border">
                <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                  <HelpCircle className="w-4 h-4 text-primary" />
                  Frequently Asked Questions
                </h4>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                  {selectedCareer.faqs.map((faq, i) => (
                    <div key={i} className="p-3 rounded-xl bg-surface/40 border border-surface-border">
                      <div className="font-semibold text-white mb-1">Q: {faq.question}</div>
                      <div className="text-text-secondary text-[11px] leading-relaxed">{faq.answer}</div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};
