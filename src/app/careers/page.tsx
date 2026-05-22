import { SectionTitle } from '@/components/ui/section-title';

export default function CareersPage() {
  return (
    <section className="container py-16">
      <div className="glass-panel p-8 rounded-3xl shadow-glow">
        <SectionTitle title="Careers" subtitle="Join a team building the next generation of enterprise AI infrastructure." />
        <div className="mt-10 grid gap-6 lg:grid-cols-2">
          <article className="rounded-3xl border border-white/10 p-6">
            <h3 className="text-xl font-semibold text-white">Open roles</h3>
            <p className="mt-3 text-slate-300">Product, engineering, growth, and operations roles for future-ready teams.</p>
          </article>
          <article className="rounded-3xl border border-white/10 p-6">
            <h3 className="text-xl font-semibold text-white">Internships</h3>
            <p className="mt-3 text-slate-300">Structured programs with mentorship, hands-on product work, and AI system exposure.</p>
          </article>
        </div>
      </div>
    </section>
  );
}
