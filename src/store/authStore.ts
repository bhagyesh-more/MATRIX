import { create } from 'zustand';
import { UserProfile } from '@/types/auth';

type AuthState = {
  user: UserProfile | null;
  accessToken: string | null;
  setUser: (user: UserProfile | null) => void;
  setAccessToken: (token: string | null) => void;
  signOut: () => void;
};

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  accessToken: null,
  setUser: (user) => set({ user }),
  setAccessToken: (token) => set({ accessToken: token }),
  signOut: () => set({ user: null, accessToken: null })
}));
