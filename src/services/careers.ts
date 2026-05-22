import api from './api';

export type JobListing = {
  id: string;
  title: string;
  department: string;
  location: string;
  status: string;
};

export const careersService = {
  list: () => api.get<JobListing[]>('/careers').then((res) => res.data),
  apply: (id: string, payload: FormData) => api.post(`/careers/${id}/apply`, payload).then((res) => res.data)
};
