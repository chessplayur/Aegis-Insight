import { create } from 'zustand';

interface AnalysisState {
  clipId: string | null;
  isLoading: boolean;
  analysis: any | null;
  insights: any[] | null;
  setClipId: (id: string) => void;
  setLoading: (loading: boolean) => void;
  setAnalysis: (analysis: any) => void;
  setInsights: (insights: any[]) => void;
  reset: () => void;
}

export const useAnalysisStore = create<AnalysisState>((set) => ({
  clipId: null,
  isLoading: false,
  analysis: null,
  insights: null,
  setClipId: (id) => set({ clipId: id }),
  setLoading: (loading) => set({ isLoading: loading }),
  setAnalysis: (analysis) => set({ analysis }),
  setInsights: (insights) => set({ insights }),
  reset: () => set({ clipId: null, analysis: null, insights: null }),
}));
