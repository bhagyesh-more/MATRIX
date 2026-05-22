import { ReactNode } from 'react';

export function AuthGuard({ children }: { children: ReactNode }) {
  return <div className="min-h-screen bg-surface text-white">{children}</div>;
}
