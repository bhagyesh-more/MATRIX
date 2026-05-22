import { ReactNode } from 'react';

export function Card({ title, description, children }: { title: string; description: string; children?: ReactNode }) {
  return (
    <article className="glass-panel rounded-3xl border border-white/10 p-6 shadow-glow">
      <h3 className="text-xl font-semibold text-white">{title}</h3>
      <p className="mt-3 text-slate-300">{description}</p>
      {children && <div className="mt-6">{children}</div>}
    </article>
  );
}
