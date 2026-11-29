import React, { useState, useEffect, useRef } from 'react';
import {
  FileText,
  UploadCloud,
  FileCheck,
  Sparkles,
  CheckCircle2,
  AlertCircle,
  Copy,
  Check,
  Zap,
  ShieldAlert,
  ArrowRight,
  TrendingUp,
} from 'lucide-react';
import { Career, ResumeResult, api } from '../api';

interface ResumePageProps {
  initialCareer?: string;
  onAskCounselor: (question: string) => void;
}

export const ResumePage: React.FC<ResumePageProps> = ({
  initialCareer = 'Software Engineer',
  onAskCounselor,
}) => {
  const [careers, setCareers] = useState<Career[]>([]);
  const [targetCareer, setTargetCareer] = useState<string>(initialCareer);
  const [activeTab, setActiveTab] = useState<'upload' | 'text'>('upload');

  // Text mode state
  const [resumeText, setResumeText] = useState<string>(
    'Computer Science graduate with experience building Python backend APIs, relational SQL databases, and responsive React web applications. Implemented authentication, clean architecture patterns, and automated test suites.'
  );
  const [education, setEducation] = useState<string>('B.Tech in Computer Science');
  const [skills, setSkills] = useState<string>('Python, SQL, React, Git, REST APIs, Docker');

  // File upload state
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [isDragging, setIsDragging] = useState<boolean>(false);
  const fileInputRef = useRef<HTMLInputElement>(null);

  // Result & loading
  const [result, setResult] = useState<ResumeResult | null>(null);
  const [aiEvaluation, setAiEvaluation] = useState<string | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState<boolean>(false);
  const [copiedIndex, setCopiedIndex] = useState<number | null>(null);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  useEffect(() => {
    api.careers().then((res) => {
      setCareers(res.careers || []);
      if (!targetCareer && res.careers?.length > 0) {
        setTargetCareer(res.careers[0].name);
      }
    });
  }, []);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setUploadedFile(e.target.files[0]);
      setErrorMessage(null);
    }
  };

  const handleDrop = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    setIsDragging(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const file = e.dataTransfer.files[0];
      const ext = file.name.split('.').pop()?.toLowerCase();
      if (['pdf', 'docx', 'txt'].includes(ext || '')) {
        setUploadedFile(file);
        setErrorMessage(null);
      } else {
        setErrorMessage('Unsupported format. Please upload a PDF, DOCX, or TXT file.');
      }
    }
  };

  const handleAnalyze = async () => {
    setIsAnalyzing(true);
    setErrorMessage(null);
    try {
      if (activeTab === 'upload' && uploadedFile) {
        const uploadRes = await api.resumeUpload(uploadedFile, targetCareer);
        setResult(uploadRes.analysis);
        setAiEvaluation(uploadRes.ai_evaluation || null);
      } else {
        const skillsArray = skills.split(',').map((s) => s.trim()).filter(Boolean);
        const res = await api.resumeAnalyze({
          career: targetCareer,
          resume_text: resumeText,
          education,
          skills: skillsArray,
        });
        setResult(res);
        setAiEvaluation(null);
      }
    } catch (err: any) {
      console.error('Failed to analyze resume:', err);
      setErrorMessage(err.message || 'Failed to analyze resume. Please check your file or try again.');
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handleCopyBullet = (text: string, idx: number) => {
    navigator.clipboard.writeText(text);
    setCopiedIndex(idx);
    setTimeout(() => setCopiedIndex(null), 2000);
  };

  return (
    <div className="p-4 md:p-8 max-w-5xl mx-auto space-y-6 animate-fadeIn">
      {/* Header */}
      <div className="space-y-1">
        <div className="flex items-center gap-2 text-xs font-mono text-secondary">
          <FileText className="w-4 h-4" />
          <span>AI ATS RESUME OPTIMIZER & PARSER</span>
        </div>
        <h2 className="text-xl md:text-3xl font-bold text-white tracking-tight">
          ATS-Friendly Resume Guidance & Document Analysis
        </h2>
        <p className="text-xs md:text-sm text-text-secondary leading-relaxed max-w-2xl">
          Upload your resume file (.PDF, .DOCX, .TXT) or paste draft sections. Our engine scans for industry keywords, parses text streams, calculates ATS alignment, and generates recruiter-ready bullet points.
        </p>
      </div>

      {/* Target Role Selector */}
      <div className="p-4 rounded-xl bg-surface border border-surface-border flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <label className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
          <span>Target Career Role:</span>
        </label>
        <select
          value={targetCareer}
          onChange={(e) => setTargetCareer(e.target.value)}
          className="h-10 px-3 rounded-lg text-xs font-medium focus:outline-none transition-all cursor-pointer min-w-[260px]"
          style={{
            backgroundColor: 'var(--input-bg)',
            color: 'var(--input-text)',
            borderColor: 'var(--input-border)',
            borderWidth: '1px',
            borderStyle: 'solid',
          }}
        >
          {careers.map((c) => (
            <option key={c.id || c.name} value={c.name}>
              {c.name} ({c.category})
            </option>
          ))}
        </select>
      </div>

      {/* Mode Switcher Tabs */}
      <div className="flex items-center gap-2 border-b border-surface-border pb-2 text-xs font-medium">
        <button
          onClick={() => setActiveTab('upload')}
          className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-all ${
            activeTab === 'upload'
              ? 'bg-primary/20 text-primary border border-primary/30 font-semibold'
              : 'text-text-secondary hover:text-white'
          }`}
        >
          <UploadCloud className="w-4 h-4" />
          <span>Upload File (.PDF, .DOCX, .TXT)</span>
        </button>
        <button
          onClick={() => setActiveTab('text')}
          className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-all ${
            activeTab === 'text'
              ? 'bg-primary/20 text-primary border border-primary/30 font-semibold'
              : 'text-text-secondary hover:text-white'
          }`}
        >
          <FileText className="w-4 h-4" />
          <span>Paste Resume Text</span>
        </button>
      </div>

      {/* File Upload Mode */}
      {activeTab === 'upload' && (
        <div className="space-y-4">
          <div
            onDragOver={(e) => {
              e.preventDefault();
              setIsDragging(true);
            }}
            onDragLeave={() => setIsDragging(false)}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current?.click()}
            className={`border-2 border-dashed rounded-2xl p-8 text-center cursor-pointer transition-all flex flex-col items-center justify-center gap-3 ${
              isDragging
                ? 'border-primary bg-primary/10 shadow-glow-primary'
                : uploadedFile
                ? 'border-accent/40 bg-accent/5'
                : 'border-surface-border bg-surface hover:border-primary/50'
            }`}
          >
            <input
              ref={fileInputRef}
              type="file"
              accept=".pdf,.docx,.txt"
              onChange={handleFileChange}
              className="hidden"
            />
            {uploadedFile ? (
              <>
                <div className="w-12 h-12 rounded-full bg-accent/20 flex items-center justify-center text-accent">
                  <FileCheck className="w-6 h-6" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-white">{uploadedFile.name}</p>
                  <p className="text-xs text-text-secondary">
                    {(uploadedFile.size / 1024).toFixed(1)} KB • Click or drop another file to replace
                  </p>
                </div>
              </>
            ) : (
              <>
                <div className="w-12 h-12 rounded-full bg-surface-elevated flex items-center justify-center text-text-secondary group-hover:text-primary">
                  <UploadCloud className="w-6 h-6" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-white">
                    Drag and drop your resume file here, or <span className="text-primary underline">browse</span>
                  </p>
                  <p className="text-xs text-text-secondary mt-0.5">
                    Supports PDF, Word (.docx), or plain text (.txt) up to 10MB
                  </p>
                </div>
              </>
            )}
          </div>

          {errorMessage && (
            <div className="p-3 rounded-xl bg-rose-500/10 border border-rose-500/20 text-rose-300 text-xs flex items-center gap-2">
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span>{errorMessage}</span>
            </div>
          )}

          <button
            onClick={handleAnalyze}
            disabled={!uploadedFile || isAnalyzing}
            className="w-full sm:w-auto px-6 py-3 rounded-xl bg-gradient-to-r from-primary to-primary-dark text-white text-xs font-semibold flex items-center justify-center gap-2 shadow-glow-primary hover:opacity-95 disabled:opacity-40 disabled:cursor-not-allowed transition-all"
          >
            <Zap className="w-4 h-4 text-accent" />
            <span>{isAnalyzing ? 'Extracting Text & Analyzing with AI...' : 'Parse Resume & Run ATS Scan'}</span>
          </button>
        </div>
      )}

      {/* Text Paste Mode */}
      {activeTab === 'text' && (
        <div className="p-6 rounded-2xl bg-surface border border-surface-border space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="text-xs font-bold text-white uppercase tracking-wider block mb-1.5">
                Education / Degree
              </label>
              <input
                type="text"
                value={education}
                onChange={(e) => setEducation(e.target.value)}
                placeholder="e.g. B.Tech Computer Science"
                className="w-full h-10 px-3 rounded-xl text-xs placeholder:text-text-secondary/50 focus:outline-none"
                style={{
                  backgroundColor: 'var(--input-bg)',
                  color: 'var(--input-text)',
                  borderColor: 'var(--input-border)',
                  borderWidth: '1px',
                  borderStyle: 'solid',
                }}
              />
            </div>
            <div>
              <label className="text-xs font-bold text-white uppercase tracking-wider block mb-1.5">
                Key Technical Skills (Comma separated)
              </label>
              <input
                type="text"
                value={skills}
                onChange={(e) => setSkills(e.target.value)}
                placeholder="Python, SQL, React, Git, etc."
                className="w-full h-10 px-3 rounded-xl text-xs placeholder:text-text-secondary/50 focus:outline-none"
                style={{
                  backgroundColor: 'var(--input-bg)',
                  color: 'var(--input-text)',
                  borderColor: 'var(--input-border)',
                  borderWidth: '1px',
                  borderStyle: 'solid',
                }}
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-bold text-white uppercase tracking-wider block mb-1.5">
              Paste Resume Draft / Summary / Project Bullet Points
            </label>
            <textarea
              value={resumeText}
              onChange={(e) => setResumeText(e.target.value)}
              rows={6}
              placeholder="Paste your resume sections, work experience, or project bullet points here..."
              className="w-full p-3.5 rounded-xl text-xs placeholder:text-text-secondary/50 focus:outline-none leading-relaxed"
              style={{
                backgroundColor: 'var(--input-bg)',
                color: 'var(--input-text)',
                borderColor: 'var(--input-border)',
                borderWidth: '1px',
                borderStyle: 'solid',
              }}
            />
          </div>

          <button
            onClick={handleAnalyze}
            disabled={isAnalyzing || !resumeText.trim()}
            className="px-6 py-2.5 rounded-xl bg-gradient-to-r from-primary to-primary-dark text-white text-xs font-semibold flex items-center justify-center gap-2 shadow-glow-primary hover:opacity-95 disabled:opacity-50 transition-all"
          >
            <Zap className="w-4 h-4 text-accent" />
            <span>{isAnalyzing ? 'Analyzing Alignment...' : 'Analyze Resume & Generate Bullets'}</span>
          </button>
        </div>
      )}

      {/* Results Section */}
      {result && (
        <div className="space-y-6 pt-2 animate-fadeIn">
          {/* Score Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-surface-elevated via-surface to-background border border-surface-border flex flex-col sm:flex-row sm:items-center justify-between gap-4 shadow-xl">
            <div className="space-y-1">
              <span className="text-[10px] font-mono text-primary-light uppercase tracking-wider">
                ATS COMPLIANCE EVALUATION
              </span>
              <h3 className="text-lg md:text-xl font-bold text-white">
                {result.career} Resume Alignment
              </h3>
              <p className="text-xs text-text-secondary max-w-lg leading-relaxed">
                {result.summary}
              </p>
            </div>

            <div className="flex items-center gap-4 bg-background/50 px-5 py-3 rounded-2xl border border-surface-border">
              <div className="text-center">
                <span className="text-[10px] font-mono text-text-secondary block">ATS MATCH SCORE</span>
                <span
                  className={`text-3xl md:text-4xl font-extrabold ${
                    result.ats_score >= 80
                      ? 'text-accent'
                      : result.ats_score >= 60
                      ? 'text-amber-400'
                      : 'text-rose-400'
                  }`}
                >
                  {result.ats_score}
                  <span className="text-xs text-text-secondary font-normal">/100</span>
                </span>
              </div>
              <div className="h-10 w-[1px] bg-surface-border" />
              <div className="text-xs space-y-1 text-text-secondary">
                <div className="flex items-center gap-1.5 text-accent">
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  <span>{result.matched_skills.length} Matched Keywords</span>
                </div>
                <div className="flex items-center gap-1.5 text-amber-400">
                  <AlertCircle className="w-3.5 h-3.5" />
                  <span>{result.missing_keywords.length} High-Impact Gaps</span>
                </div>
              </div>
            </div>
          </div>

          {/* AI ATS Recruiter Critique (if available from Gemini) */}
          {aiEvaluation && (
            <div className="p-6 rounded-2xl bg-surface-elevated border border-primary/30 space-y-3">
              <div className="flex items-center gap-2 text-xs font-semibold text-primary">
                <Sparkles className="w-4 h-4 text-accent" />
                <span>Gemini AI Recruiter Evaluation</span>
              </div>
              <div className="text-xs text-text-primary leading-relaxed whitespace-pre-line bg-background/40 p-4 rounded-xl border border-surface-border font-sans">
                {aiEvaluation}
              </div>
            </div>
          )}

          {/* Keywords Breakdown */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="p-5 rounded-2xl bg-surface border border-surface-border space-y-3">
              <div className="flex items-center gap-2 text-xs font-bold text-accent">
                <CheckCircle2 className="w-4 h-4" />
                <span>Detected Core Skills ({result.matched_skills.length})</span>
              </div>
              <div className="flex flex-wrap gap-1.5">
                {result.matched_skills.length > 0 ? (
                  result.matched_skills.map((skill) => (
                    <span
                      key={skill}
                      className="px-2.5 py-1 rounded-lg bg-accent/10 border border-accent/20 text-accent text-xs font-medium"
                    >
                      ✓ {skill}
                    </span>
                  ))
                ) : (
                  <span className="text-xs text-text-secondary italic">No exact target keywords detected yet.</span>
                )}
              </div>
            </div>

            <div className="p-5 rounded-2xl bg-surface border border-surface-border space-y-3">
              <div className="flex items-center gap-2 text-xs font-bold text-amber-400">
                <AlertCircle className="w-4 h-4" />
                <span>Missing High-Impact ATS Keywords ({result.missing_keywords.length})</span>
              </div>
              <div className="flex flex-wrap gap-1.5">
                {result.missing_keywords.length > 0 ? (
                  result.missing_keywords.map((kw) => (
                    <span
                      key={kw}
                      className="px-2.5 py-1 rounded-lg bg-amber-400/10 border border-amber-400/20 text-amber-300 text-xs font-medium"
                    >
                      + {kw}
                    </span>
                  ))
                ) : (
                  <span className="text-xs text-accent">Great job! All critical target keywords were identified.</span>
                )}
              </div>
            </div>
          </div>

          {/* Tailored XYZ Formula Bullets */}
          <div className="p-6 rounded-2xl bg-surface border border-surface-border space-y-4">
            <div className="flex items-center justify-between">
              <div className="space-y-0.5">
                <h4 className="text-sm font-bold text-white flex items-center gap-2">
                  <Sparkles className="w-4 h-4 text-primary" />
                  <span>Tailored XYZ-Formatted Project Bullet Points</span>
                </h4>
                <p className="text-[11px] text-text-secondary">
                  Formatted as: Accomplished [X] as measured by [Y] by doing [Z].
                </p>
              </div>
            </div>

            <div className="space-y-3">
              {result.tailored_bullet_points.map((bullet, idx) => (
                <div
                  key={idx}
                  className="p-3.5 rounded-xl bg-surface-elevated border border-surface-border flex items-start justify-between gap-3 group hover:border-primary/40 transition-all"
                >
                  <p className="text-xs text-text-primary leading-relaxed font-sans">{bullet}</p>
                  <button
                    onClick={() => handleCopyBullet(bullet, idx)}
                    className="p-1.5 rounded-lg bg-surface hover:bg-primary/20 text-text-secondary hover:text-primary transition-all shrink-0"
                    title="Copy bullet point"
                  >
                    {copiedIndex === idx ? (
                      <Check className="w-3.5 h-3.5 text-accent" />
                    ) : (
                      <Copy className="w-3.5 h-3.5" />
                    )}
                  </button>
                </div>
              ))}
            </div>
          </div>

          {/* Action Verbs Recommended */}
          <div className="p-5 rounded-2xl bg-surface border border-surface-border space-y-3">
            <h4 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
              <TrendingUp className="w-3.5 h-3.5 text-accent" />
              <span>Recommended High-Impact Action Verbs</span>
            </h4>
            <div className="flex flex-wrap gap-2">
              {result.action_verbs_recommended.map((verb) => (
                <span
                  key={verb}
                  className="px-2.5 py-1 rounded-md bg-surface-elevated border border-surface-border text-xs text-text-secondary hover:text-white transition-colors"
                >
                  {verb}
                </span>
              ))}
            </div>
          </div>

          {/* Improvement Tips */}
          <div className="p-5 rounded-2xl bg-surface border border-surface-border space-y-2">
            <h4 className="text-xs font-bold text-white uppercase tracking-wider">
              ATS Optimization Checklist:
            </h4>
            <ul className="space-y-1.5 text-xs text-text-secondary">
              {result.improvement_tips.map((tip, i) => (
                <li key={i} className="flex items-start gap-2">
                  <span className="text-primary font-bold">•</span>
                  <span>{tip}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}
    </div>
  );
};
