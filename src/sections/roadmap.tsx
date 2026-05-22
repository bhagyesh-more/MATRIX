export function RoadmapSection() {
  const milestones = [
    { quarter: 'Q1', focus: 'Platform foundation and role-based access.' },
    { quarter: 'Q2', focus: 'Blog CMS, products system, and careers portal.' },
    { quarter: 'Q3', focus: 'AI assistant architecture, semantic search, and analytics.' },
    { quarter: 'Q4', focus: 'Enterprise integrations, audit logs, and multi-tenant readiness.' }
  ];

  return (
    <section className="container mx-auto py-20">
      <div className="glass-panel rounded-3xl border border-white/10 p-8 shadow-glow">
        <div className="mb-8">
          <p className="text-sm uppercase tracking-[0.3em] text-accent">Roadmap</p>
          <h2 className="mt-3 text-3xl font-display font-semibold text-white">A future-ready launch plan.</h2>
        </div>
        <div className="grid gap-6 lg:grid-cols-4">
          {milestones.map((item) => (
            <div key={item.quarter} className="rounded-3xl bg-[#11131b] p-6">
              <p className="text-sm uppercase tracking-[0.3em] text-slate-400">{item.quarter}</p>
              <p className="mt-4 text-white">{item.focus}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
