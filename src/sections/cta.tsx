import { Button } from '@/components/ui/button';

export function CtaSection() {
  return (
    <section className="container mx-auto py-20">
      <div className="glass-panel rounded-[2rem] border border-white/10 p-12 text-center shadow-glow">
        <h2 className="text-3xl font-display font-semibold text-white">Launch a premium technology ecosystem with Matrix.</h2>
        <p className="mx-auto mt-4 max-w-2xl text-slate-300">
          Built with scalable APIs, admin tooling, and AI-ready architecture to support enterprise SaaS experiences.
        </p>
        <div className="mt-10 flex flex-col items-center gap-4 sm:flex-row sm:justify-center">
          <Button>Book a demo</Button>
          <Button className="bg-white/10 text-white">View architecture</Button>
        </div>
      </div>
    </section>
  );
}
