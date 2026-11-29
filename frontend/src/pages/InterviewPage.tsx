import React, { useState, useEffect } from 'react';
import {
  Briefcase,
  Mic,
  MicOff,
  Sparkles,
  CheckCircle2,
  AlertCircle,
  HelpCircle,
  Play,
  RotateCcw,
  Volume2,
} from 'lucide-react';
import { Career, InterviewQuestion, InterviewFeedback, api } from '../api';

interface InterviewPageProps {
  initialCareer?: string;
  isListening: boolean;
  onStartListening: (onResult?: (text: string) => void) => void;
  onStopListening: () => void;
  interimTranscript: string;
  onSpeak: (text: string) => void;
}

export const InterviewPage: React.FC<InterviewPageProps> = ({
  initialCareer = 'AI Engineer',
  isListening,
  onStartListening,
  onStopListening,
  interimTranscript,
  onSpeak,
}) => {
  const [careers, setCareers] = useState<Career[]>([]);
  const [selectedCareer, setSelectedCareer] = useState<string>(initialCareer);
  const [questions, setQuestions] = useState<InterviewQuestion[]>([]);
  const [selectedQuestion, setSelectedQuestion] = useState<InterviewQuestion | null>(null);
  const [userAnswer, setUserAnswer] = useState<string>('');
  const [feedback, setFeedback] = useState<InterviewFeedback | null>(null);
  const [isEvaluating, setIsEvaluating] = useState<boolean>(false);
  const [categoryFilter, setCategoryFilter] = useState<string>('all');

  useEffect(() => {
    api.careers().then((res) => {
      setCareers(res.careers || []);
      if (!selectedCareer && res.careers?.length > 0) {
        setSelectedCareer(res.careers[0].name);
      }
    });
  }, []);

  useEffect(() => {
    if (initialCareer) {
      setSelectedCareer(initialCareer);
    }
  }, [initialCareer]);

  useEffect(() => {
    if (!selectedCareer) return;

    api.interviewQuestions(selectedCareer).then((res) => {
      const qList = res.questions || [];
      setQuestions(qList);
      if (qList.length > 0) {
        setSelectedQuestion(qList[0]);
      }
      setFeedback(null);
      setUserAnswer('');
    });
  }, [selectedCareer]);

  // Handle voice transcript into the interview answer textarea
  useEffect(() => {
    if (interimTranscript) {
      setUserAnswer((prev) => (prev ? `${prev} ${interimTranscript}` : interimTranscript));
    }
  }, [interimTranscript]);

  const handleEvaluate = async () => {
    if (!selectedQuestion || !userAnswer.trim()) return;

    if (isListening) onStopListening();

    setIsEvaluating(true);
    try {
      const fb = await api.interviewFeedback(
        selectedCareer,
        selectedQuestion.question,
        userAnswer.trim()
      );
      setFeedback(fb);
    } catch (err) {
      console.error('Failed to evaluate answer:', err);
    } finally {
      setIsEvaluating(false);
    }
  };

  const filteredQuestions = questions.filter((q) => {
    if (categoryFilter === 'all') return true;
    return q.category.toLowerCase().includes(categoryFilter.toLowerCase());
  });

  return (
    <div className="p-4 md:p-8 max-w-6xl mx-auto space-y-6 animate-fadeIn">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-2 text-xs font-mono text-amber-300">
            <Briefcase className="w-4 h-4" />
            <span>INTERVIEW LAB SIMULATION</span>
          </div>
          <h2 className="text-xl md:text-2xl font-bold text-white tracking-tight mt-1">
            Technical & HR Practice Lab
          </h2>
          <p className="text-xs text-text-secondary mt-0.5">
            Simulate realistic interview questions for {selectedCareer}. Speak or type your answers to receive instant scoring and critique.
          </p>
        </div>

        {/* Career Selector */}
        <div className="flex items-center gap-2">
          <select
            value={selectedCareer}
            onChange={(e) => setSelectedCareer(e.target.value)}
            className="h-10 px-3 rounded-xl bg-surface-elevated border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
          >
            {careers.map((c) => (
              <option key={c.id || c.name} value={c.name}>
                {c.name}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Main Grid: Question Picker + Practice Playground */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left Column: Question List */}
        <div className="space-y-3">
          <div className="flex items-center justify-between text-xs font-bold text-white uppercase tracking-wider">
            <span>Interview Questions</span>
            <span className="font-mono text-text-secondary text-[11px] font-normal">
              {filteredQuestions.length} available
            </span>
          </div>

          {/* Category Filter Buttons */}
          <div className="flex gap-1.5 overflow-x-auto pb-1">
            {['all', 'technical', 'behavioral'].map((cat) => (
              <button
                key={cat}
                onClick={() => setCategoryFilter(cat)}
                className={`px-2.5 py-1 rounded-lg text-[11px] font-medium capitalize transition-all ${
                  categoryFilter === cat
                    ? 'bg-primary text-white'
                    : 'bg-surface border border-surface-border text-text-secondary hover:text-white'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>

          <div className="space-y-2 max-h-[550px] overflow-y-auto pr-1">
            {filteredQuestions.map((q) => {
              const isSelected = selectedQuestion?.id === q.id;
              return (
                <div
                  key={q.id}
                  onClick={() => {
                    setSelectedQuestion(q);
                    setFeedback(null);
                    setUserAnswer('');
                  }}
                  className={`cursor-pointer p-3.5 rounded-xl border text-xs text-left transition-all ${
                    isSelected
                      ? 'bg-surface-elevated border-primary text-white shadow-sm'
                      : 'bg-surface border-surface-border text-text-secondary hover:border-surface-border/80 hover:text-white'
                  }`}
                >
                  <span className="text-[10px] font-mono uppercase text-accent font-semibold block mb-1">
                    {q.category}
                  </span>
                  <p className="line-clamp-2 leading-snug">{q.question}</p>
                </div>
              );
            })}
          </div>
        </div>

        {/* Right Column: Practice Playground */}
        <div className="lg:col-span-2 space-y-4">
          {selectedQuestion ? (
            <div className="p-6 rounded-2xl bg-surface border border-surface-border space-y-5">
              {/* Question Header */}
              <div className="space-y-2">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-mono px-2.5 py-0.5 rounded-full bg-accent/15 text-accent border border-accent/30 font-semibold">
                    {selectedQuestion.category}
                  </span>
                  <button
                    onClick={() => onSpeak(selectedQuestion.question)}
                    className="flex items-center gap-1 text-[11px] text-primary hover:text-primary-light"
                    title="Read question aloud"
                  >
                    <Volume2 className="w-3.5 h-3.5" />
                    <span>Read Aloud</span>
                  </button>
                </div>

                <h3 className="text-base md:text-lg font-bold text-white leading-snug">
                  {selectedQuestion.question}
                </h3>

                <p className="text-xs text-text-secondary italic">
                  💡 Hint: {selectedQuestion.tips}
                </p>
              </div>

              {/* Answer Input Textarea */}
              <div className="space-y-2">
                <div className="flex items-center justify-between">
                  <label className="text-xs font-bold text-white uppercase tracking-wider">
                    Your Response
                  </label>
                  <button
                    type="button"
                    onClick={isListening ? onStopListening : () => onStartListening((t) => setUserAnswer(t))}
                    className={`flex items-center gap-1.5 px-2.5 py-1 rounded-lg text-xs font-medium transition-all ${
                      isListening
                        ? 'bg-accent text-background font-semibold animate-pulse shadow-glow-accent'
                        : 'bg-surface-elevated border border-surface-border text-accent hover:bg-accent/10'
                    }`}
                  >
                    {isListening ? <MicOff className="w-3.5 h-3.5" /> : <Mic className="w-3.5 h-3.5" />}
                    <span>{isListening ? 'Listening... Speak Answer' : 'Record by Voice'}</span>
                  </button>
                </div>

                <textarea
                  value={userAnswer}
                  onChange={(e) => setUserAnswer(e.target.value)}
                  rows={5}
                  placeholder="Structure your answer with situation, approach, trade-offs, and technical metrics..."
                  className="w-full p-3.5 rounded-xl bg-surface-elevated border border-surface-border text-xs text-white placeholder:text-text-secondary/50 focus:outline-none focus:border-primary leading-relaxed"
                />
              </div>

              {/* Evaluate Button */}
              <div className="flex gap-2">
                <button
                  onClick={handleEvaluate}
                  disabled={!userAnswer.trim() || isEvaluating}
                  className="px-6 py-2.5 rounded-xl bg-gradient-to-r from-primary to-primary-dark text-white text-xs font-medium flex items-center gap-2 shadow-glow-primary hover:opacity-95 disabled:opacity-50 transition-all"
                >
                  <Sparkles className="w-4 h-4 text-accent" />
                  <span>{isEvaluating ? 'Evaluating Answer...' : 'Evaluate My Answer'}</span>
                </button>
              </div>

              {/* Feedback Display */}
              {feedback && (
                <div className="pt-4 border-t border-surface-border space-y-4 animate-fadeIn">
                  <div className="flex items-center justify-between p-4 rounded-xl bg-surface-elevated border border-surface-border">
                    <div>
                      <span className="text-[10px] font-mono text-text-secondary uppercase">Performance Score</span>
                      <div className="text-2xl font-mono font-extrabold text-white">
                        {feedback.score}/100
                      </div>
                    </div>
                    <p className="text-xs text-text-secondary max-w-md text-right">
                      {feedback.critique}
                    </p>
                  </div>

                  {/* Strengths & Improvements */}
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-3.5 text-xs">
                    <div className="p-4 rounded-xl bg-emerald-500/5 border border-emerald-500/20 space-y-1.5">
                      <span className="font-bold text-emerald-400 flex items-center gap-1.5">
                        <CheckCircle2 className="w-4 h-4" />
                        Demonstrated Strengths
                      </span>
                      <ul className="space-y-1 text-text-secondary text-[11px]">
                        {feedback.strengths?.map((s, i) => (
                          <li key={i}>• {s}</li>
                        ))}
                      </ul>
                    </div>

                    <div className="p-4 rounded-xl bg-amber-500/5 border border-amber-500/20 space-y-1.5">
                      <span className="font-bold text-amber-400 flex items-center gap-1.5">
                        <AlertCircle className="w-4 h-4" />
                        Recommendations to Improve
                      </span>
                      <ul className="space-y-1 text-text-secondary text-[11px]">
                        {feedback.areas_for_improvement?.map((s, i) => (
                          <li key={i}>• {s}</li>
                        ))}
                      </ul>
                    </div>
                  </div>

                  {/* Model Sample Answer */}
                  <div className="p-4 rounded-xl bg-surface-elevated/70 border border-surface-border space-y-1 text-xs">
                    <span className="font-bold text-primary flex items-center justify-between">
                      <span>Expert Reference Answer:</span>
                      <button
                        onClick={() => onSpeak(feedback.sample_answer)}
                        className="text-[10px] text-accent flex items-center gap-1 hover:underline"
                      >
                        <Volume2 className="w-3 h-3" />
                        <span>Listen</span>
                      </button>
                    </span>
                    <p className="text-text-secondary leading-relaxed pt-1 text-[11px]">
                      {feedback.sample_answer}
                    </p>
                  </div>
                </div>
              )}
            </div>
          ) : (
            <div className="p-12 text-center text-xs text-text-secondary">
              Select an interview question on the left to start practice mode.
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
