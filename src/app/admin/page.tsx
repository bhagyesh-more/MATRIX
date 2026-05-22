import { SectionTitle } from '@/components/ui/section-title';

export default function AdminPage() {
  return (
    <section className="container py-16">
      <div className="glass-panel p-8 rounded-3xl shadow-glow">
        <SectionTitle title="Admin console" subtitle="Enterprise controls for users, products, content, and analytics." />
        <div className="mt-10 grid gap-6 lg:grid-cols-3">
          {['User Management', 'Product Ops', 'Blog CMS', 'Career Applications', 'Audit Logs', 'Notifications'].map((item) => (
            <div key={item} className="rounded-3xl border border-white/10 p-6">
              <h3 className="text-lg font-semibold text-white">{item}</h3>
              <p className="mt-3 text-slate-300">Manage critical workflows with granular roles, permissions, and analytics.</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
