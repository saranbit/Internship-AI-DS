import React, { useState, useEffect, useCallback } from 'react';
import { Sidebar, NavTab } from './components/Sidebar';
import { Header } from './components/Header';
import { DashboardPage } from './pages/DashboardPage';
import { CounselorPage } from './pages/CounselorPage';
import { ExplorerPage } from './pages/ExplorerPage';
import { RoadmapsPage } from './pages/RoadmapsPage';
import { RecommendationsPage } from './pages/RecommendationsPage';
import { SkillGapPage } from './pages/SkillGapPage';
import { ResumePage } from './pages/ResumePage';
import { InterviewPage } from './pages/InterviewPage';
import { SettingsPage } from './pages/SettingsPage';
import { CoursesPage } from './pages/CoursesPage';
import { AuthModal } from './components/AuthModal';
import { useSpeech } from './hooks/useSpeech';
import { ChatMessage, User as UserType, api } from './api';

export function App() {
  const [currentTab, setCurrentTab] = useState<NavTab>('dashboard');
  const [sidebarCollapsed, setSidebarCollapsed] = useState<boolean>(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState<boolean>(false);

  // Active SQLite session ID
  const [sessionId, setSessionId] = useState<string>(() => {
    return localStorage.getItem('careervoice_session_id') || `session-${Math.random().toString(36).substring(2, 8)}`;
  });

  // Active UI Color Palette
  const [currentTheme, setCurrentTheme] = useState<string>(() => {
    return localStorage.getItem('careervoice_theme') || 'cyber';
  });

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', currentTheme);
    localStorage.setItem('careervoice_theme', currentTheme);
  }, [currentTheme]);

  // User Authentication State
  const [currentUser, setCurrentUser] = useState<UserType | null>(() => {
    try {
      const saved = localStorage.getItem('careervoice_user');
      return saved ? JSON.parse(saved) : null;
    } catch {
      return null;
    }
  });
  const [isAuthModalOpen, setIsAuthModalOpen] = useState<boolean>(false);

  // Initialize guest user on first visit if none exists
  useEffect(() => {
    if (!currentUser) {
      api.auth
        .guest()
        .then((res) => {
          localStorage.setItem('careervoice_user', JSON.stringify(res.user));
          localStorage.setItem('careervoice_token', res.token);
          setCurrentUser(res.user);
          api.auth.linkSession(res.user.id, sessionId);
        })
        .catch(console.warn);
    }
  }, []);

  // Chat conversation state
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [isLoading, setIsLoading] = useState<boolean>(false);

  // Selected career context for cross-page navigation
  const [selectedCareerContext, setSelectedCareerContext] = useState<string>('AI Engineer');

  // Voice Hook
  const {
    isListening,
    interimTranscript,
    speechError,
    startListening,
    stopListening,
    isSpeaking,
    isPaused,
    speak,
    pauseSpeech,
    resumeSpeech,
    stopSpeech,
    voices,
    selectedVoice,
    setSelectedVoice,
    speechRate,
    setSpeechRate,
    autoSpeak,
    setAutoSpeak,
  } = useSpeech();

  // Save session ID to local storage
  useEffect(() => {
    localStorage.setItem('careervoice_session_id', sessionId);
    loadChatHistory(sessionId);
  }, [sessionId]);

  const loadChatHistory = async (sid: string) => {
    try {
      const res = await api.history(sid);
      setMessages(res.messages || []);
    } catch (err) {
      console.warn('Could not load chat history:', err);
    }
  };

  // Send message to backend and handle assistant reply
  const handleSendMessage = useCallback(
    async (text: string) => {
      if (!text.trim()) return;

      const userMsg: ChatMessage = {
        role: 'user',
        content: text.trim(),
        created_at: new Date().toISOString(),
      };

      setMessages((prev) => [...prev, userMsg]);
      setIsLoading(true);

      try {
        const res = await api.chat(text.trim(), sessionId, autoSpeak);
        const assistantMsg: ChatMessage = {
          role: 'assistant',
          content: res.message,
          speech_text: res.speech_text,
          intent: res.intent,
          career: res.career,
          created_at: res.timestamp || new Date().toISOString(),
        };

        setMessages((prev) => [...prev, assistantMsg]);

        // If auto-speak is enabled, speak the answer
        if (autoSpeak) {
          speak(res.speech_text || res.message);
        }
      } catch (err) {
        const errorMsg: ChatMessage = {
          role: 'assistant',
          content: `⚠️ Error contacting counselor: ${err instanceof Error ? err.message : String(err)}. Please ensure the FastAPI backend is running.`,
          created_at: new Date().toISOString(),
        };
        setMessages((prev) => [...prev, errorMsg]);
      } finally {
        setIsLoading(false);
      }
    },
    [sessionId, autoSpeak, speak]
  );

  // Quick Action Handlers
  const handleSendPromptFromDashboard = (prompt: string) => {
    setCurrentTab('counselor');
    handleSendMessage(prompt);
  };

  const handleStartVoiceFromDashboard = () => {
    setCurrentTab('counselor');
    startListening((recognizedText) => {
      if (recognizedText) {
        handleSendMessage(recognizedText);
      }
    });
  };

  const handleAskAboutCareer = (careerName: string) => {
    setSelectedCareerContext(careerName);
    setCurrentTab('counselor');
    handleSendMessage(`Tell me all about becoming a ${careerName}, required skills, and learning roadmap.`);
  };

  const handleCheckRoadmap = (careerName: string) => {
    setSelectedCareerContext(careerName);
    setCurrentTab('roadmaps');
  };

  const handleCheckSkillGap = (careerName: string) => {
    setSelectedCareerContext(careerName);
    setCurrentTab('skill-gap');
  };

  const handleNewChat = async () => {
    const newId = `session-${Math.random().toString(36).substring(2, 8)}`;
    setSessionId(newId);
    setMessages([]);
    setCurrentTab('counselor');
  };

  const handleClearHistory = async () => {
    try {
      await api.clearHistory(sessionId);
      setMessages([]);
      stopSpeech();
    } catch (err) {
      console.error('Failed to clear history:', err);
    }
  };

  const handleTestVoice = () => {
    speak('Hello! CareerVoice AI speech synthesis is working smoothly. Speak your ambition and discover your future.');
  };

  return (
    <div className="min-h-screen bg-background text-text-primary flex">
      {/* Sidebar Navigation */}
      <Sidebar
        currentTab={currentTab}
        onSelectTab={(tab) => {
          setCurrentTab(tab);
          setMobileMenuOpen(false);
        }}
        onNewChat={handleNewChat}
        collapsed={sidebarCollapsed}
        onToggleCollapse={() => setSidebarCollapsed(!sidebarCollapsed)}
        sessionId={sessionId}
        currentUser={currentUser}
        onOpenAuth={() => setIsAuthModalOpen(true)}
      />

      {/* Main Content Area */}
      <div
        className={`flex-1 flex flex-col min-h-screen transition-all duration-300 ${
          sidebarCollapsed ? 'ml-20' : 'ml-0 md:ml-64'
        }`}
      >
        {/* Sticky Top Header */}
        <Header
          currentTab={currentTab}
          currentTheme={currentTheme}
          onThemeChange={setCurrentTheme}
          isListening={isListening}
          isSpeaking={isSpeaking}
          speechError={speechError}
          onToggleListen={isListening ? stopListening : () => startListening((t) => handleSendMessage(t))}
          onStopSpeak={stopSpeech}
          autoSpeak={autoSpeak}
          onToggleAutoSpeak={() => setAutoSpeak(!autoSpeak)}
          onClearHistory={handleClearHistory}
          onOpenMobileMenu={() => setMobileMenuOpen(true)}
          currentUser={currentUser}
          onOpenAuth={() => setIsAuthModalOpen(true)}
        />

        {/* View Routing */}
        <main className="flex-1 overflow-x-hidden">
          {currentTab === 'dashboard' && (
            <DashboardPage
              onSelectTab={setCurrentTab}
              onSendPrompt={handleSendPromptFromDashboard}
              onStartVoice={handleStartVoiceFromDashboard}
              isListening={isListening}
            />
          )}

          {currentTab === 'counselor' && (
            <CounselorPage
              messages={messages}
              isLoading={isLoading}
              onSendMessage={handleSendMessage}
              onClearMessages={handleClearHistory}
              isListening={isListening}
              onStartListening={(cb) => startListening(cb || ((t) => handleSendMessage(t)))}
              onStopListening={stopListening}
              speechError={speechError}
              interimTranscript={interimTranscript}
              isSpeaking={isSpeaking}
              isPaused={isPaused}
              onSpeak={speak}
              onPauseSpeak={pauseSpeech}
              onResumeSpeak={resumeSpeech}
              onStopSpeak={stopSpeech}
            />
          )}

          {currentTab === 'explorer' && (
            <ExplorerPage
              onSelectTab={setCurrentTab}
              onAskAboutCareer={handleAskAboutCareer}
              onCheckRoadmap={handleCheckRoadmap}
              onCheckSkillGap={handleCheckSkillGap}
            />
          )}

          {currentTab === 'roadmaps' && (
            <RoadmapsPage
              initialCareer={selectedCareerContext}
              sessionId={sessionId}
              onAskCounselor={handleSendPromptFromDashboard}
            />
          )}

          {currentTab === 'courses' && (
            <CoursesPage onAskInChat={handleSendPromptFromDashboard} />
          )}

          {currentTab === 'recommendations' && (
            <RecommendationsPage
              onAskCounselor={handleSendPromptFromDashboard}
              onOpenRoadmap={handleCheckRoadmap}
            />
          )}

          {currentTab === 'skill-gap' && (
            <SkillGapPage
              initialCareer={selectedCareerContext}
              onAskCounselor={handleSendPromptFromDashboard}
              onOpenRoadmap={handleCheckRoadmap}
            />
          )}

          {currentTab === 'resume' && (
            <ResumePage
              initialCareer={selectedCareerContext}
              onAskCounselor={handleSendPromptFromDashboard}
            />
          )}

          {currentTab === 'interview' && (
            <InterviewPage
              initialCareer={selectedCareerContext}
              isListening={isListening}
              onStartListening={startListening}
              onStopListening={stopListening}
              interimTranscript={interimTranscript}
              onSpeak={speak}
            />
          )}

          {currentTab === 'settings' && (
            <SettingsPage
              sessionId={sessionId}
              onUpdateSessionId={setSessionId}
              onClearHistory={handleClearHistory}
              voices={voices}
              selectedVoice={selectedVoice}
              onSelectVoice={setSelectedVoice}
              speechRate={speechRate}
              onUpdateSpeechRate={setSpeechRate}
              autoSpeak={autoSpeak}
              onToggleAutoSpeak={() => setAutoSpeak(!autoSpeak)}
              onTestVoice={handleTestVoice}
              currentTheme={currentTheme}
              onThemeChange={setCurrentTheme}
            />
          )}
        </main>
      </div>

      {/* Mobile Drawer Backdrop */}
      {mobileMenuOpen && (
        <div
          className="fixed inset-0 z-50 bg-black/60 md:hidden"
          onClick={() => setMobileMenuOpen(false)}
        />
      )}

      {/* User Authentication & Profile Modal */}
      <AuthModal
        isOpen={isAuthModalOpen}
        onClose={() => setIsAuthModalOpen(false)}
        currentUser={currentUser}
        onUserChange={setCurrentUser}
        currentSessionId={sessionId}
      />
    </div>
  );
}

export default App;
