import { SectionTitle } from '@/components/ui/section-title';

export default function AboutPage() {
  return (
    <section className="container">
      <div className="glass-panel p-8 rounded-3xl shadow-glow">
        <SectionTitle title="Our mission" subtitle="A premium platform built for the next era of AI and enterprise." />
        <div className="grid gap-8 lg:grid-cols-3 mt-10 text-slate-300">
          <article className="space-y-4">
            <h3 className="text-xl font-semibold text-white">Vision</h3>
            <p>
              Matrix is designed to unify product operations, content workflows, and AI automation for global teams.
            </p>
          </article>
          <article className="space-y-4">
            <h3 className="text-xl font-semibold text-white">Values</h3>
            <p>
              Clarity, security, and extensibility are core to every experience and integration point.
            </p>
          </article>
          <article className="space-y-4">
            <h3 className="text-xl font-semibold text-white">Roadmap</h3>
            <p>
              Modular services, generative AI assistants, semantic search, and enterprise-grade dashboards.
            </p>
          </article>
        </div>
      </div>
    </section>
  );
}
