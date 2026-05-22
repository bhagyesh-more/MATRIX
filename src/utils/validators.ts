import { z } from 'zod';

export const signInSchema = z.object({
  email: z.string().email('Enter a valid email address'),
  password: z.string().min(8, 'Password must contain at least 8 characters')
});

export const applicationSchema = z.object({
  fullName: z.string().min(1),
  email: z.string().email(),
  resumeUrl: z.string().url().optional(),
  coverLetter: z.string().optional()
});
