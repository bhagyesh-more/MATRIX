import { create } from 'zustand';

type UiState = {
  mobileMenuOpen: boolean;
  setMobileMenuOpen: (value: boolean) => void;
};

export const useUiStore = create<UiState>((set) => ({
  mobileMenuOpen: false,
  setMobileMenuOpen: (value) => set({ mobileMenuOpen: value })
}));
