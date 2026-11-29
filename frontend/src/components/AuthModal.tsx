import React, { useState } from 'react';
import { User, LogIn, UserPlus, Shield, X, CheckCircle2, AlertCircle, Sparkles } from 'lucide-react';
import { api, User as UserType } from '../api';

interface AuthModalProps {
  isOpen: boolean;
  onClose: () => void;
  currentUser: UserType | null;
  onUserChange: (user: UserType) => void;
  currentSessionId: string;
}

export const AuthModal: React.FC<AuthModalProps> = ({
  isOpen,
  onClose,
  currentUser,
  onUserChange,
  currentSessionId,
}) => {
  const [mode, setMode] = useState<'login' | 'register' | 'guest'>('login');
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  if (!isOpen) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setLoading(true);

    try {
      if (mode === 'login') {
        const res = await api.auth.login(email, password);
        localStorage.setItem('careervoice_user', JSON.stringify(res.user));
        localStorage.setItem('careervoice_token', res.token);
        onUserChange(res.user);
        await api.auth.linkSession(res.user.id, currentSessionId);
        onClose();
      } else if (mode === 'register') {
        const res = await api.auth.register(name, email, password);
        localStorage.setItem('careervoice_user', JSON.stringify(res.user));
        localStorage.setItem('careervoice_token', res.token);
        onUserChange(res.user);
        await api.auth.linkSession(res.user.id, currentSessionId);
        onClose();
      } else if (mode === 'guest') {
        const res = await api.auth.guest();
        localStorage.setItem('careervoice_user', JSON.stringify(res.user));
        localStorage.setItem('careervoice_token', res.token);
        onUserChange(res.user);
        await api.auth.linkSession(res.user.id, currentSessionId);
        onClose();
      }
    } catch (err: any) {
      setError(err.message || 'Authentication failed. Please verify your credentials.');
    } finally {
      setLoading(false);
    }
  };

  const handleSignOut = async () => {
    localStorage.removeItem('careervoice_user');
    localStorage.removeItem('careervoice_token');
    const guestRes = await api.auth.guest();
    localStorage.setItem('careervoice_user', JSON.stringify(guestRes.user));
    localStorage.setItem('careervoice_token', guestRes.token);
    onUserChange(guestRes.user);
    onClose();
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-sm animate-fadeIn">
      <div className="relative w-full max-w-md rounded-2xl bg-surface border border-surface-border p-6 shadow-2xl space-y-5">
        {/* Close Button */}
        <button
          onClick={onClose}
          className="absolute right-4 top-4 p-1.5 rounded-lg text-text-secondary hover:text-white hover:bg-surface-elevated transition-colors"
        >
          <X className="w-4 h-4" />
        </button>

        {/* Modal Header */}
        <div className="space-y-1">
          <div className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-primary/10 text-primary text-[11px] font-semibold">
            <Shield className="w-3.5 h-3.5" />
            <span>Secure Career Account</span>
          </div>
          <h3 className="text-xl font-bold text-white tracking-tight">
            {currentUser && !currentUser.is_guest
              ? 'Your Profile & Session'
              : mode === 'login'
              ? 'Welcome Back to CareerVoice'
              : mode === 'register'
              ? 'Create Your Career Profile'
              : 'Guest Exploration'}
          </h3>
          <p className="text-xs text-text-secondary">
            Save roadmaps, track ATS resume scores, and persist your AI conversations.
          </p>
        </div>

        {/* Signed In View */}
        {currentUser && !currentUser.is_guest ? (
          <div className="space-y-4 pt-2">
            <div className="p-4 rounded-xl bg-surface-elevated border border-surface-border space-y-2">
              <div className="flex items-center gap-2">
                <div className="w-8 h-8 rounded-full bg-primary/20 text-primary font-bold flex items-center justify-center text-sm">
                  {currentUser.name.charAt(0).toUpperCase()}
                </div>
                <div>
                  <p className="text-xs font-bold text-white">{currentUser.name}</p>
                  <p className="text-[11px] text-text-secondary">{currentUser.email}</p>
                </div>
              </div>
              <div className="pt-2 border-t border-surface-border text-[11px] text-text-secondary flex items-center justify-between">
                <span>Account Status:</span>
                <span className="text-accent font-semibold flex items-center gap-1">
                  <CheckCircle2 className="w-3 h-3" /> Authenticated Member
                </span>
              </div>
            </div>

            <button
              onClick={handleSignOut}
              className="w-full py-2.5 rounded-xl border border-rose-500/30 text-rose-300 text-xs font-semibold hover:bg-rose-500/10 transition-colors"
            >
              Sign Out & Switch to Guest Mode
            </button>
          </div>
        ) : (
          <>
            {/* Mode Switch Tabs */}
            <div className="grid grid-cols-3 gap-1 bg-surface-elevated p-1 rounded-xl text-xs font-medium border border-surface-border">
              <button
                type="button"
                onClick={() => {
                  setMode('login');
                  setError(null);
                }}
                className={`py-1.5 rounded-lg transition-all ${
                  mode === 'login' ? 'bg-primary text-white shadow-sm font-semibold' : 'text-text-secondary hover:text-white'
                }`}
              >
                Sign In
              </button>
              <button
                type="button"
                onClick={() => {
                  setMode('register');
                  setError(null);
                }}
                className={`py-1.5 rounded-lg transition-all ${
                  mode === 'register' ? 'bg-primary text-white shadow-sm font-semibold' : 'text-text-secondary hover:text-white'
                }`}
              >
                Register
              </button>
              <button
                type="button"
                onClick={() => {
                  setMode('guest');
                  setError(null);
                }}
                className={`py-1.5 rounded-lg transition-all ${
                  mode === 'guest' ? 'bg-primary text-white shadow-sm font-semibold' : 'text-text-secondary hover:text-white'
                }`}
              >
                Guest
              </button>
            </div>

            {error && (
              <div className="p-3 rounded-xl bg-rose-500/10 border border-rose-500/20 text-rose-300 text-xs flex items-center gap-2">
                <AlertCircle className="w-4 h-4 shrink-0" />
                <span>{error}</span>
              </div>
            )}

            <form onSubmit={handleSubmit} className="space-y-3 pt-1">
              {mode === 'register' && (
                <div>
                  <label className="text-[11px] font-bold text-white uppercase tracking-wider block mb-1">
                    Your Name
                  </label>
                  <input
                    type="text"
                    required
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    placeholder="e.g. Alex Johnson"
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
              )}

              {mode !== 'guest' ? (
                <>
                  <div>
                    <label className="text-[11px] font-bold text-white uppercase tracking-wider block mb-1">
                      Email Address
                    </label>
                    <input
                      type="email"
                      required
                      value={email}
                      onChange={(e) => setEmail(e.target.value)}
                      placeholder="student@example.com"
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
                    <label className="text-[11px] font-bold text-white uppercase tracking-wider block mb-1">
                      Password (min. 6 characters)
                    </label>
                    <input
                      type="password"
                      required
                      value={password}
                      onChange={(e) => setPassword(e.target.value)}
                      placeholder="••••••••"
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
                </>
              ) : (
                <div className="p-3.5 rounded-xl bg-surface-elevated border border-surface-border text-xs text-text-secondary space-y-1.5">
                  <p className="text-white font-medium">Instant Anonymous Exploration</p>
                  <p className="text-[11px] leading-relaxed">
                    Explore all 45+ careers, try speech recognition, and test resume ATS without creating a password. You can convert to a full account anytime.
                  </p>
                </div>
              )}

              <button
                type="submit"
                disabled={loading}
                className="w-full h-10 mt-2 rounded-xl bg-gradient-to-r from-primary to-primary-dark text-white text-xs font-semibold flex items-center justify-center gap-2 shadow-glow-primary hover:opacity-95 disabled:opacity-50 transition-all"
              >
                {loading ? (
                  <span>Processing...</span>
                ) : mode === 'login' ? (
                  <>
                    <LogIn className="w-3.5 h-3.5" />
                    <span>Sign In to Account</span>
                  </>
                ) : mode === 'register' ? (
                  <>
                    <UserPlus className="w-3.5 h-3.5" />
                    <span>Create Free Account</span>
                  </>
                ) : (
                  <>
                    <Sparkles className="w-3.5 h-3.5 text-accent" />
                    <span>Continue as Guest</span>
                  </>
                )}
              </button>
            </form>
          </>
        )}
      </div>
    </div>
  );
};
