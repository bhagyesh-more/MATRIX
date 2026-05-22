import { SectionTitle } from '@/components/ui/section-title';

export default function BlogPage() {
  return (
    <section className="container py-16">
      <div className="glass-panel p-8 rounded-3xl shadow-glow">
        <SectionTitle title="Blog & insights" subtitle="Thought leadership for product, AI, and operating systems." />
        <div className="mt-10 grid gap-6 lg:grid-cols-3">
          {['AI systems', 'Product strategy', 'Future infrastructure'].map((topic) => (
            <article key={topic} className="rounded-3xl border border-white/10 p-6 hover:border-accent transition">
              <span className="inline-flex rounded-full bg-white/5 px-3 py-1 text-xs uppercase tracking-[0.2em] text-slate-300">
                {topic}
              </span>
              <h3 className="mt-4 text-xl font-semibold text-white">{topic} for modern teams</h3>
              <p className="mt-3 text-slate-300">Explore new ways to build trusted products, governance, and AI tooling with a premium design system.</p>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
