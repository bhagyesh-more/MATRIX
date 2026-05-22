import api from './api';

export type ProductSummary = {
  id: string;
  title: string;
  status: string;
  summary: string;
};

export const productService = {
  list: () => api.get<ProductSummary[]>('/products').then((res) => res.data),
  get: (id: string) => api.get<ProductSummary>(`/products/${id}`).then((res) => res.data)
};
