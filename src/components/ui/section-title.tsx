export function SectionTitle({ title, subtitle }: { title: string; subtitle: string }) {
  return (
    <div className="space-y-3">
      <p className="text-sm uppercase tracking-[0.3em] text-accent/80">Matrix platform</p>
      <h2 className="text-3xl font-display font-semibold text-white sm:text-4xl">{title}</h2>
      <p className="max-w-2xl text-slate-300">{subtitle}</p>
    </div>
  );
}
