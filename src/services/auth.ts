import api from './api';
import { SignInData, UserProfile } from '@/types/auth';

export const authService = {
  signIn: (data: SignInData) => api.post('/auth/login', data).then((res) => res.data),
  refreshToken: () => api.post('/auth/refresh').then((res) => res.data),
  signOut: () => api.post('/auth/logout').then((res) => res.data),
  profile: () => api.get<UserProfile>('/users/me').then((res) => res.data)
};
