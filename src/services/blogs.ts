import api from './api';

export type BlogPostSummary = {
  id: string;
  title: string;
  category: string;
  excerpt: string;
  publishedAt: string;
};

export const blogService = {
  list: () => api.get<BlogPostSummary[]>('/blogs').then((res) => res.data),
  get: (id: string) => api.get<BlogPostSummary>(`/blogs/${id}`).then((res) => res.data)
};
