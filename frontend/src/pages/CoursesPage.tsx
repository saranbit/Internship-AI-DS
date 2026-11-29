import React, { useState, useEffect } from 'react';
import { Search, ExternalLink, BookOpen, Clock, Award, Filter, MessageSquare, Sparkles } from 'lucide-react';
import { api, StudyResource } from '../api';
import { ThreeDIcon } from '../components/ThreeDIcon';

interface CoursesPageProps {
  onAskInChat: (query: string) => void;
}

export function CoursesPage({ onAskInChat }: CoursesPageProps) {
  const [courses, setCourses] = useState<StudyResource[]>([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<string>('All');
  const [isLoading, setIsLoading] = useState<boolean>(true);

  const categories = [
    'All',
    'Artificial Intelligence',
    'Full Stack Web Development',
    'Cloud & DevOps',
    'Cybersecurity',
    'Data Science & Analytics',
    'Data Structures & Algorithms',
    'Mobile Development',
    'Computer Science Foundations',
  ];

  useEffect(() => {
    loadCourses();
  }, [selectedCategory]);

  const loadCourses = async () => {
    setIsLoading(true);
    try {
      const catParam = selectedCategory === 'All' ? undefined : selectedCategory;
      const res = await api.courses(catParam);
      setCourses(res.courses || []);
    } catch (err) {
      console.error('Failed to load study resources:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!searchQuery.trim()) {
      loadCourses();
      return;
    }
    setIsLoading(true);
    try {
      const res = await api.searchCourses(searchQuery.trim());
      setCourses(res.courses || []);
    } catch (err) {
      console.error('Search failed:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const filteredCourses = courses.filter((c) => {
    if (!searchQuery) return true;
    const q = searchQuery.toLowerCase();
    return (
      c.title.toLowerCase().includes(q) ||
      c.provider.toLowerCase().includes(q) ||
      c.description.toLowerCase().includes(q) ||
      c.skills.some((s) => s.toLowerCase().includes(q))
    );
  });

  return (
    <div className="max-w-7xl mx-auto space-y-6">
      {/* Hero Header with 3D Visual Accent */}
      <div className="relative overflow-hidden rounded-2xl glass-panel-elevated p-6 md:p-8 border border-surface-border">
        <div className="absolute -right-6 -bottom-6 opacity-20 pointer-events-none">
          <ThreeDIcon kind="courses" size="xl" className="w-64 h-64" />
        </div>

        <div className="relative z-10 max-w-2xl space-y-3">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-primary/10 border border-primary/20 text-xs font-semibold text-primary">
            <Sparkles className="w-3.5 h-3.5" />
            <span>Verified Curricula & Platforms</span>
          </div>

          <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight">
            Online Study Hub & Certified Courses
          </h1>
          <p className="text-sm text-text-secondary leading-relaxed">
            Free and certified university tracks from Harvard, DeepLearning.AI, freeCodeCamp, MIT, and Coursera.
            Every course includes verified links, estimated duration, and syllabus highlights.
          </p>

          {/* Search Bar */}
          <form onSubmit={handleSearch} className="pt-2 flex items-center gap-2">
            <div className="relative flex-1">
              <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 w-4 h-4 text-text-muted" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search courses, skills (e.g. PyTorch, React, Docker, SQL, DSA)..."
                className="w-full pl-10 pr-4 py-2.5 rounded-xl bg-surface-elevated border border-surface-border text-sm text-white placeholder:text-text-secondary focus:border-primary focus:outline-none transition-colors"
              />
            </div>
            <button
              type="submit"
              className="px-5 py-2.5 rounded-xl bg-primary hover:bg-primary-hover text-white text-sm font-semibold transition-all shadow-md shadow-primary/20"
            >
              Search
            </button>
          </form>
        </div>
      </div>

      {/* Category Pills */}
      <div className="flex items-center gap-2 overflow-x-auto pb-2 scrollbar-none">
        <Filter className="w-4 h-4 text-text-muted flex-shrink-0 ml-1" />
        {categories.map((cat) => {
          const isSelected = selectedCategory === cat;
          return (
            <button
              key={cat}
              onClick={() => setSelectedCategory(cat)}
              className={`px-3.5 py-1.5 rounded-lg text-xs font-medium whitespace-nowrap transition-all ${
                isSelected
                  ? 'bg-primary text-white shadow-sm font-semibold'
                  : 'glass-panel text-text-secondary hover:text-white hover:border-surface-border'
              }`}
            >
              {cat}
            </button>
          );
        })}
      </div>

      {/* Course Grid */}
      {isLoading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {[1, 2, 3, 4, 5, 6].map((i) => (
            <div key={i} className="h-64 rounded-2xl glass-panel animate-pulse" />
          ))}
        </div>
      ) : filteredCourses.length === 0 ? (
        <div className="text-center py-16 rounded-2xl glass-panel">
          <BookOpen className="w-12 h-12 text-text-muted mx-auto mb-3" />
          <h3 className="text-base font-semibold text-white">No courses match your query</h3>
          <p className="text-xs text-text-secondary mt-1">
            Try adjusting your search keywords or clear the category filter.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {filteredCourses.map((crs) => (
            <div
              key={crs.id}
              className="card-3d rounded-2xl glass-panel p-5 flex flex-col justify-between border border-surface-border group"
            >
              <div className="space-y-3">
                {/* Header row with 3D Icon & Cost badge */}
                <div className="flex items-start justify-between gap-3">
                  <div className="flex items-center gap-3">
                    <ThreeDIcon kind={crs.category} size="sm" />
                    <div>
                      <span className="text-[11px] font-mono text-accent uppercase tracking-wider block">
                        {crs.provider}
                      </span>
                      <h3 className="text-sm font-bold text-white group-hover:text-primary transition-colors line-clamp-2">
                        {crs.title}
                      </h3>
                    </div>
                  </div>
                </div>

                {/* Metadata Pills */}
                <div className="flex flex-wrap items-center gap-2 text-[11px] text-text-secondary pt-1">
                  <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-white/5 border border-white/5">
                    <Award className="w-3 h-3 text-primary" />
                    {crs.cost}
                  </span>
                  <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-white/5 border border-white/5">
                    <Clock className="w-3 h-3 text-text-muted" />
                    {crs.duration}
                  </span>
                  <span className="px-2 py-0.5 rounded-md bg-primary/10 text-primary-light font-medium">
                    {crs.difficulty}
                  </span>
                </div>

                {/* Description */}
                <p className="text-xs text-text-secondary leading-relaxed line-clamp-3">
                  {crs.description}
                </p>

                {/* Skills tags */}
                <div className="flex flex-wrap gap-1.5 pt-1">
                  {crs.skills.slice(0, 4).map((skill, idx) => (
                    <span
                      key={idx}
                      className="text-[10px] px-2 py-0.5 rounded bg-surface-elevated text-text-secondary border border-surface-border"
                    >
                      {skill}
                    </span>
                  ))}
                  {crs.skills.length > 4 && (
                    <span className="text-[10px] px-1.5 py-0.5 rounded text-text-muted">
                      +{crs.skills.length - 4}
                    </span>
                  )}
                </div>
              </div>

              {/* Action Buttons */}
              <div className="pt-4 mt-4 border-t border-surface-border flex items-center justify-between gap-2">
                <button
                  onClick={() => onAskInChat(`Tell me how to start studying ${crs.title} and what prerequisite skills I need.`)}
                  className="flex items-center gap-1.5 text-xs text-text-secondary hover:text-accent transition-colors"
                  title="Ask Counselor about this course"
                >
                  <MessageSquare className="w-3.5 h-3.5" />
                  <span>Ask AI Counselor</span>
                </button>

                <a
                  href={crs.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-primary/15 hover:bg-primary text-primary-light hover:text-white text-xs font-semibold transition-all shadow-sm"
                >
                  <span>Open Course</span>
                  <ExternalLink className="w-3 h-3" />
                </a>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
