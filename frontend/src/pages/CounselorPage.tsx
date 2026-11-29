import React, { useState, useRef, useEffect } from 'react';
import {
  Send,
  Mic,
  MicOff,
  Volume2,
  VolumeX,
  Copy,
  Check,
  RotateCcw,
  Sparkles,
  Bot,
  User,
  AlertCircle,
  Pause,
  Play,
  Square,
} from 'lucide-react';
import { MarkdownRenderer } from '../components/MarkdownRenderer';
import { ChatMessage, api } from '../api';

interface CounselorPageProps {
  messages: ChatMessage[];
  isLoading: boolean;
  onSendMessage: (text: string) => void;
  onClearMessages: () => void;
  isListening: boolean;
  onStartListening: (onResult?: (text: string) => void) => void;
  onStopListening: () => void;
  speechError: string | null;
  interimTranscript: string;
  isSpeaking: boolean;
  isPaused: boolean;
  onSpeak: (text: string) => void;
  onPauseSpeak: () => void;
  onResumeSpeak: () => void;
  onStopSpeak: () => void;
}

export const CounselorPage: React.FC<CounselorPageProps> = ({
  messages,
  isLoading,
  onSendMessage,
  onClearMessages,
  isListening,
  onStartListening,
  onStopListening,
  speechError,
  interimTranscript,
  isSpeaking,
  isPaused,
  onSpeak,
  onPauseSpeak,
  onResumeSpeak,
  onStopSpeak,
}) => {
  const [inputText, setInputText] = useState('');
  const [copiedIndex, setCopiedIndex] = useState<number | null>(null);
  const [speakingMessageIndex, setSpeakingMessageIndex] = useState<number | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  // Auto-scroll to bottom
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isLoading, interimTranscript]);

  // When speech recognition produces interim or final results
  useEffect(() => {
    if (interimTranscript) {
      setInputText(interimTranscript);
    }
  }, [interimTranscript]);

  const handleSend = (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (!inputText.trim() || isLoading) return;

    if (isListening) {
      onStopListening();
    }

    onSendMessage(inputText.trim());
    setInputText('');
  };

  const handleCopy = (text: string, index: number) => {
    navigator.clipboard.writeText(text);
    setCopiedIndex(index);
    setTimeout(() => setCopiedIndex(null), 2000);
  };

  const handleTogglePlayMessage = (text: string, index: number) => {
    if (speakingMessageIndex === index && isSpeaking) {
      if (isPaused) {
        onResumeSpeak();
      } else {
        onPauseSpeak();
      }
    } else {
      setSpeakingMessageIndex(index);
      onSpeak(text);
    }
  };

  const handleRegenerate = () => {
    // Find last user message
    for (let i = messages.length - 1; i >= 0; i--) {
      if (messages[i].role === 'user') {
        onSendMessage(messages[i].content);
        break;
      }
    }
  };

  const formatTime = (ts?: string) => {
    if (!ts) return '';
    try {
      const d = new Date(ts);
      return d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    } catch {
      return '';
    }
  };

  const followUpChips = [
    'What skills should I learn next?',
    'What is the salary breakdown?',
    'Show learning roadmap phases',
    'How do I prepare for interviews?',
    'Analyze my skill gap',
  ];

  return (
    <div className="flex flex-col h-[calc(100vh-4rem)] max-w-5xl mx-auto p-2 md:p-6 animate-fadeIn">
      {/* Chat Messages Area */}
      <div className="flex-1 overflow-y-auto pr-1 md:pr-3 space-y-4">
        {messages.length === 0 ? (
          <div className="h-full flex flex-col items-center justify-center text-center p-6 space-y-5 max-w-lg mx-auto">
            {/* Interactive 3D Voice Orb */}
            <div
              className="relative group cursor-pointer"
              onClick={() => (isListening ? onStopListening() : onStartListening())}
              title={isListening ? 'Click to stop listening' : 'Click 3D Orb to speak your question'}
            >
              <div className="w-24 h-24 rounded-full orb-3d flex items-center justify-center transition-transform transform group-hover:scale-105 shadow-2xl">
                <div className="w-16 h-16 rounded-full orb-inner-glow flex items-center justify-center">
                  {isListening ? (
                    <Mic className="w-8 h-8 text-white animate-pulse" />
                  ) : (
                    <Bot className="w-8 h-8 text-white drop-shadow-md" />
                  )}
                </div>
              </div>
              <span className="absolute -inset-2 rounded-full border border-primary/40 animate-ping pointer-events-none opacity-40" />
            </div>

            <div>
              <h3 className="text-lg font-extrabold text-white tracking-tight">
                Speak Your Ambition. Discover Your Future.
              </h3>
              <p className="text-xs text-text-secondary mt-1.5 leading-relaxed">
                Tap the 3D Orb or type below. Ask any technical doubt, career roadmap, or request online study courses with certified links.
              </p>
            </div>

            {/* Categorized Quick Question Chips */}
            <div className="space-y-2 pt-1 w-full">
              <div className="text-[10px] font-semibold uppercase tracking-wider text-accent">
                🧠 Popular Technical & Career Doubts (RAG)
              </div>
              <div className="flex flex-wrap justify-center gap-2">
                <button
                  onClick={() => onSendMessage('Where can I learn Machine Learning online for free?')}
                  className="px-3 py-1.5 rounded-full bg-surface border border-surface-border hover:border-primary text-xs text-text-secondary hover:text-white transition-all shadow-sm"
                >
                  🎓 Free ML Courses Online
                </button>
                <button
                  onClick={() => onSendMessage('Explain Docker vs Virtual Machines')}
                  className="px-3 py-1.5 rounded-full bg-surface border border-surface-border hover:border-primary text-xs text-text-secondary hover:text-white transition-all shadow-sm"
                >
                  🐳 Docker vs. VMs
                </button>
                <button
                  onClick={() => onSendMessage('What is backpropagation in AI?')}
                  className="px-3 py-1.5 rounded-full bg-surface border border-surface-border hover:border-primary text-xs text-text-secondary hover:text-white transition-all shadow-sm"
                >
                  🧠 What is Backpropagation?
                </button>
                <button
                  onClick={() => onSendMessage('What is SQL indexing and how does it speed up queries?')}
                  className="px-3 py-1.5 rounded-full bg-surface border border-surface-border hover:border-primary text-xs text-text-secondary hover:text-white transition-all shadow-sm"
                >
                  ⚡ SQL Indexing Explained
                </button>
                <button
                  onClick={() => onSendMessage('How do I transition to tech from a non-CS background?')}
                  className="px-3 py-1.5 rounded-full bg-surface border border-surface-border hover:border-primary text-xs text-text-secondary hover:text-white transition-all shadow-sm"
                >
                  🚀 Non-CS Career Switch
                </button>
                <button
                  onClick={() => onSendMessage('How do I become an AI Engineer?')}
                  className="px-3 py-1.5 rounded-full bg-surface border border-surface-border hover:border-primary text-xs text-text-secondary hover:text-white transition-all shadow-sm"
                >
                  🗺️ AI Engineer Roadmap
                </button>
              </div>
            </div>
          </div>
        ) : (
          messages.map((msg, index) => {
            const isUser = msg.role === 'user';
            const isCurrentlySpeaking = speakingMessageIndex === index && isSpeaking;

            return (
              <div
                key={index}
                className={`flex gap-3 text-xs md:text-sm animate-fadeIn ${
                  isUser ? 'justify-end' : 'justify-start'
                }`}
              >
                {!isUser && (
                  <div className="w-8 h-8 rounded-xl bg-surface-elevated border border-primary/20 flex-shrink-0 flex items-center justify-center mt-0.5 shadow-sm">
                    <Bot className="w-4 h-4 text-primary" />
                  </div>
                )}

                <div
                  className={`relative group max-w-[85%] md:max-w-[75%] rounded-2xl p-3.5 md:p-4 shadow-sm ${
                    isUser
                      ? 'bg-gradient-to-r from-primary to-primary-dark text-white rounded-br-sm'
                      : 'bg-surface border border-surface-border text-text-primary rounded-bl-sm'
                  }`}
                >
                  {/* Meta header for career badges */}
                  {!isUser && (msg.career || msg.intent) && (
                    <div className="flex items-center gap-1.5 mb-2 pb-2 border-b border-surface-border/40">
                      {msg.career && (
                        <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-primary/10 text-primary-light border border-primary/20 font-medium">
                          {msg.career}
                        </span>
                      )}
                      {msg.intent && (
                        <span className="text-[9px] font-mono uppercase text-text-secondary/70">
                          {msg.intent}
                        </span>
                      )}
                    </div>
                  )}

                  {/* Message Content */}
                  {isUser ? (
                    <p className="whitespace-pre-wrap leading-relaxed">{msg.content}</p>
                  ) : (
                    <div className="prose-custom">
                      <MarkdownRenderer content={msg.content} />
                    </div>
                  )}

                  {/* Footer / Controls */}
                  <div className="mt-2.5 pt-2 flex items-center justify-between gap-3 text-[10px] text-text-secondary border-t border-white/5">
                    <span className="text-[9px] font-mono opacity-60">
                      {formatTime(msg.created_at)}
                    </span>

                    {!isUser && (
                      <div className="flex items-center gap-1.5">
                        {/* Audio Speak / Pause Button */}
                        <button
                          onClick={() => handleTogglePlayMessage(msg.speech_text || msg.content, index)}
                          className={`p-1 rounded hover:bg-white/10 transition-colors ${
                            isCurrentlySpeaking ? 'text-accent' : 'text-text-secondary hover:text-white'
                          }`}
                          title={
                            isCurrentlySpeaking
                              ? isPaused
                                ? 'Resume speaking'
                                : 'Pause speaking'
                              : 'Speak answer aloud'
                          }
                        >
                          {isCurrentlySpeaking ? (
                            isPaused ? (
                              <Play className="w-3.5 h-3.5" />
                            ) : (
                              <Pause className="w-3.5 h-3.5" />
                            )
                          ) : (
                            <Volume2 className="w-3.5 h-3.5" />
                          )}
                        </button>

                        {/* Stop Voice */}
                        {isCurrentlySpeaking && (
                          <button
                            onClick={onStopSpeak}
                            className="p-1 rounded text-red-400 hover:bg-white/10"
                            title="Stop speech"
                          >
                            <Square className="w-3.5 h-3.5" />
                          </button>
                        )}

                        {/* Copy Message */}
                        <button
                          onClick={() => handleCopy(msg.content, index)}
                          className="p-1 rounded text-text-secondary hover:text-white hover:bg-white/10 transition-colors"
                          title="Copy response"
                        >
                          {copiedIndex === index ? (
                            <Check className="w-3.5 h-3.5 text-accent" />
                          ) : (
                            <Copy className="w-3.5 h-3.5" />
                          )}
                        </button>
                      </div>
                    )}
                  </div>
                </div>

                {isUser && (
                  <div className="w-8 h-8 rounded-xl bg-primary/20 border border-primary/30 flex-shrink-0 flex items-center justify-center mt-0.5">
                    <User className="w-4 h-4 text-primary-light" />
                  </div>
                )}
              </div>
            );
          })
        )}

        {/* Loading Indicator */}
        {isLoading && (
          <div className="flex gap-3 text-sm animate-fadeIn">
            <div className="w-8 h-8 rounded-xl bg-surface-elevated border border-primary/20 flex-shrink-0 flex items-center justify-center">
              <Bot className="w-4 h-4 text-primary animate-pulse" />
            </div>
            <div className="bg-surface border border-surface-border rounded-2xl p-4 flex items-center gap-2 text-text-secondary">
              <div className="flex gap-1">
                <span className="w-2 h-2 rounded-full bg-primary animate-bounce [animation-delay:-0.3s]" />
                <span className="w-2 h-2 rounded-full bg-primary animate-bounce [animation-delay:-0.15s]" />
                <span className="w-2 h-2 rounded-full bg-primary animate-bounce" />
              </div>
              <span className="text-xs">Consulting career intelligence base...</span>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Suggested Follow-up Chips (shown when chat is active and not loading) */}
      {messages.length > 0 && !isLoading && (
        <div className="py-2 flex items-center gap-2 overflow-x-auto text-[11px] no-scrollbar">
          <span className="text-text-secondary text-[10px] font-mono whitespace-nowrap">Suggested:</span>
          {followUpChips.map((chip, idx) => (
            <button
              key={idx}
              onClick={() => onSendMessage(chip)}
              className="px-2.5 py-1 rounded-full bg-surface border border-surface-border hover:border-primary/50 text-text-secondary hover:text-white whitespace-nowrap transition-colors"
            >
              {chip}
            </button>
          ))}
          <button
            onClick={handleRegenerate}
            className="px-2.5 py-1 rounded-full bg-surface border border-surface-border hover:border-accent text-accent whitespace-nowrap flex items-center gap-1 transition-colors"
            title="Regenerate last response"
          >
            <RotateCcw className="w-3 h-3" />
            <span>Regenerate</span>
          </button>
        </div>
      )}

      {/* Input Form & Voice Controls */}
      <div className="pt-2">
        {speechError && (
          <div className="mb-2 p-2 rounded-lg bg-red-500/10 border border-red-500/30 text-red-300 text-xs flex items-center gap-2">
            <AlertCircle className="w-4 h-4 flex-shrink-0" />
            <span className="flex-1">{speechError}</span>
          </div>
        )}

        <form
          onSubmit={handleSend}
          className="relative flex items-center bg-surface border border-surface-border rounded-2xl shadow-xl focus-within:border-primary/70 transition-all p-1.5"
        >
          {/* Microphone Button */}
          <button
            type="button"
            onClick={isListening ? onStopListening : () => onStartListening()}
            className={`p-2.5 rounded-xl transition-all flex items-center justify-center ${
              isListening
                ? 'bg-accent text-background animate-pulse shadow-glow-accent'
                : 'text-text-secondary hover:text-white hover:bg-surface-elevated'
            }`}
            title={isListening ? 'Click to stop listening' : 'Start speaking'}
          >
            {isListening ? <MicOff className="w-5 h-5" /> : <Mic className="w-5 h-5 text-accent" />}
          </button>

          {/* Text Input */}
          <input
            ref={inputRef}
            type="text"
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            placeholder={
              isListening
                ? 'Listening... Speak your career question'
                : "Type your career question or click mic to speak..."
            }
            className="flex-1 bg-transparent px-3 py-2 text-xs md:text-sm text-white placeholder:text-text-secondary/60 focus:outline-none"
            disabled={isLoading}
          />

          {/* Send Button */}
          <button
            type="submit"
            disabled={!inputText.trim() || isLoading}
            className="p-2.5 rounded-xl bg-gradient-to-r from-primary to-primary-dark text-white hover:opacity-90 disabled:opacity-30 disabled:cursor-not-allowed transition-all shadow-glow-primary"
            title="Send message"
          >
            <Send className="w-4 h-4" />
          </button>
        </form>

        <div className="flex items-center justify-between mt-2 px-1 text-[11px] text-text-secondary/70">
          <span>Press Enter to send. Supports voice input & offline audio generation.</span>
          <button
            onClick={onClearMessages}
            className="hover:text-red-400 transition-colors"
          >
            Clear conversation
          </button>
        </div>
      </div>
    </div>
  );
};
