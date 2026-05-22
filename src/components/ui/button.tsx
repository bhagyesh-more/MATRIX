import { ReactNode } from 'react';

export function Button({ children, className, ...props }: { children: ReactNode; className?: string } & React.ButtonHTMLAttributes<HTMLButtonElement>) {
  return (
    <button
      className={`rounded-full bg-accent px-6 py-3 text-sm font-semibold text-black transition hover:brightness-110 ${className ?? ''}`}
      {...props}
    >
      {children}
    </button>
  );
}
