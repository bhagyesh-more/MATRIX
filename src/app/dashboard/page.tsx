import { SectionTitle } from '@/components/ui/section-title';

export default function DashboardPage() {
  return (
    <section className="container py-16">
      <div className="glass-panel p-8 rounded-3xl shadow-glow">
        <SectionTitle title="User dashboard" subtitle="Access your profile, notifications, analytics, and activity history." />
        <div className="mt-10 grid gap-6 lg:grid-cols-2">
          <div className="rounded-3xl border border-white/10 p-6">
            <h3 className="text-lg font-semibold text-white">Profile management</h3>
            <p className="mt-3 text-slate-300">Secure account controls, custom preferences, and identity access.</p>
          </div>
          <div className="rounded-3xl border border-white/10 p-6">
            <h3 className="text-lg font-semibold text-white">Activity history</h3>
            <p className="mt-3 text-slate-300">Review audit history, notifications, and product engagement in one place.</p>
          </div>
        </div>
      </div>
    </section>
  );
}
