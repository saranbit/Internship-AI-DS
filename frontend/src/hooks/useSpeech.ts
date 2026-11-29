import { useState, useEffect, useRef, useCallback } from 'react';

// TypeScript interfaces for Web Speech API
interface IWindow extends Window {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  SpeechRecognition?: any;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  webkitSpeechRecognition?: any;
}

export function findBestFemaleVoice(available: SpeechSynthesisVoice[]): SpeechSynthesisVoice | undefined {
  if (!available || available.length === 0) return undefined;

  const english = available.filter((v) => v.lang.startsWith('en'));
  const pool = english.length > 0 ? english : available;

  const femaleIdentifiers = [
    'zira',      // Windows Microsoft Zira (Female)
    'jenny',     // Microsoft Jenny Online (Natural) - English (US)
    'aria',      // Microsoft Aria Online (Natural) - English (US)
    'samantha',  // Apple macOS Samantha (Female)
    'female',    // Explicit female identifier (e.g. Google UK English Female)
    'victoria',  // Apple Victoria
    'karen',     // Australian female
    'hazel',     // UK female
    'sonia',     // UK female
    'natasha',   // AU female
    'sara',      // Edge female
    'michelle',  // Edge female
    'clara',     // Edge female
    'serena',    // UK female
    'stephanie', // US female
    'eva',       // Windows Eva
  ];

  for (const id of femaleIdentifiers) {
    const match = pool.find((v) => v.name.toLowerCase().includes(id));
    if (match) return match;
  }

  // Google US English is female by default in Chrome
  const google = pool.find((v) => v.name.toLowerCase().includes('google us english'));
  if (google) return google;

  // Fallback: exclude known male names
  const maleNames = ['david', 'mark', 'george', 'guy', 'richard', 'james', 'brian', 'male'];
  const nonMale = pool.find((v) => !maleNames.some((m) => v.name.toLowerCase().includes(m)));
  if (nonMale) return nonMale;

  return pool[0];
}

export function useSpeech() {
  const [isListening, setIsListening] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [interimTranscript, setInterimTranscript] = useState('');
  const [speechError, setSpeechError] = useState<string | null>(null);

  const [isSpeaking, setIsSpeaking] = useState(false);
  const [isPaused, setIsPaused] = useState(false);
  const [voices, setVoices] = useState<SpeechSynthesisVoice[]>([]);
  const [selectedVoice, setSelectedVoice] = useState<string>('');
  const [speechRate, setSpeechRate] = useState<number>(1.0);
  const [autoSpeak, setAutoSpeak] = useState<boolean>(false);

  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const recognitionRef = useRef<any>(null);
  const synthRef = useRef<SpeechSynthesis | null>(null);

  // Load available speech synthesis voices
  useEffect(() => {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      synthRef.current = window.speechSynthesis;

      const updateVoices = () => {
        const available = window.speechSynthesis.getVoices();
        setVoices(available);
        if (available.length > 0 && !selectedVoice) {
          // Default to a natural, crystal-clear female voice
          const defaultFemale = findBestFemaleVoice(available);
          if (defaultFemale) setSelectedVoice(defaultFemale.name);
        }
      };

      updateVoices();
      if (window.speechSynthesis.onvoiceschanged !== undefined) {
        window.speechSynthesis.onvoiceschanged = updateVoices;
      }
    }
  }, [selectedVoice]);

  // Clean text for speech
  const cleanForSpeech = (text: string): string => {
    return text
      .replace(/```[\s\S]*?```/g, ' Code block omitted. ')
      .replace(/`([^`]+)`/g, '$1')
      .replace(/[#*_~>|]+/g, '')
      .replace(/https?:\/\/\S+/g, '')
      .replace(/[-+]\s+/g, '')
      .replace(/\s+/g, ' ')
      .trim();
  };

  // Start Voice Input (Speech-to-Text)
  const startListening = useCallback((onResultCallback?: (text: string) => void) => {
    setSpeechError(null);
    setTranscript('');
    setInterimTranscript('');

    const win = window as unknown as IWindow;
    const SpeechRecognitionConstructor = win.SpeechRecognition || win.webkitSpeechRecognition;

    if (!SpeechRecognitionConstructor) {
      setSpeechError('Speech recognition is not supported in this browser. Please type your message or try Google Chrome / Microsoft Edge.');
      return;
    }

    try {
      if (recognitionRef.current) {
        recognitionRef.current.abort();
      }

      const recognition = new SpeechRecognitionConstructor();
      recognition.continuous = false;
      recognition.interimResults = true;
      recognition.lang = 'en-US';

      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      recognition.onstart = () => {
        setIsListening(true);
        setSpeechError(null);
      };

      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      recognition.onresult = (event: any) => {
        let interim = '';
        let final = '';

        for (let i = event.resultIndex; i < event.results.length; i++) {
          const trans = event.results[i][0].transcript;
          if (event.results[i].isFinal) {
            final += trans;
          } else {
            interim += trans;
          }
        }

        if (interim) setInterimTranscript(interim);
        if (final) {
          setTranscript(final);
          setInterimTranscript('');
          if (onResultCallback) {
            onResultCallback(final);
          }
        }
      };

      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      recognition.onerror = (event: any) => {
        setIsListening(false);
        if (event.error === 'not-allowed') {
          setSpeechError('Microphone permission was denied. Please allow microphone access in your browser settings.');
        } else if (event.error === 'no-speech') {
          setSpeechError('No speech was detected. Please try again.');
        } else {
          setSpeechError(`Microphone error (${event.error}). Please check your audio input device.`);
        }
      };

      recognition.onend = () => {
        setIsListening(false);
      };

      recognitionRef.current = recognition;
      recognition.start();
    } catch (err) {
      setIsListening(false);
      setSpeechError(`Could not access microphone: ${err instanceof Error ? err.message : String(err)}`);
    }
  }, []);

  // Stop Voice Input
  const stopListening = useCallback(() => {
    if (recognitionRef.current) {
      recognitionRef.current.stop();
      setIsListening(false);
    }
  }, []);

  // Speak Text (Text-to-Speech)
  const speak = useCallback(
    (text: string) => {
      if (!synthRef.current) return;

      synthRef.current.cancel(); // Stop any currently speaking audio
      const cleaned = cleanForSpeech(text);
      if (!cleaned) return;

      const utterance = new SpeechSynthesisUtterance(cleaned);
      utterance.rate = speechRate;
      utterance.pitch = 1.05; // Slightly elevated pitch for female voice natural clarity

      let v = voices.find((item) => item.name === selectedVoice);
      if (!v) {
        v = findBestFemaleVoice(voices);
      }
      if (v) utterance.voice = v;

      utterance.onstart = () => {
        setIsSpeaking(true);
        setIsPaused(false);
      };

      utterance.onend = () => {
        setIsSpeaking(false);
        setIsPaused(false);
      };

      utterance.onerror = () => {
        setIsSpeaking(false);
        setIsPaused(false);
      };

      synthRef.current.speak(utterance);
    },
    [speechRate, selectedVoice, voices]
  );

  const pauseSpeech = useCallback(() => {
    if (synthRef.current && isSpeaking && !isPaused) {
      synthRef.current.pause();
      setIsPaused(true);
    }
  }, [isSpeaking, isPaused]);

  const resumeSpeech = useCallback(() => {
    if (synthRef.current && isPaused) {
      synthRef.current.resume();
      setIsPaused(false);
    }
  }, [isPaused]);

  const stopSpeech = useCallback(() => {
    if (synthRef.current) {
      synthRef.current.cancel();
      setIsSpeaking(false);
      setIsPaused(false);
    }
  }, []);

  return {
    isListening,
    transcript,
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
  };
}
