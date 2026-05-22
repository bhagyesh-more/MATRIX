import { motion } from 'framer-motion';
import { Button } from '@/components/ui/button';

export function HeroSection() {
  return (
    <section className="relative overflow-hidden py-24">
      <div className="container mx-auto relative z-10">
        <motion.div initial={{ opacity: 0, y: 24 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.9 }}>
          <p className="mb-4 text-sm uppercase tracking-[0.3em] text-accent">Futuristic technology ecosystem</p>
          <h1 className="max-w-4xl text-5xl font-display font-semibold leading-tight text-white md:text-6xl">
            Matrix is the premium AI-ready platform for product, analytics, and enterprise systems.
          </h1>
          <p className="mt-6 max-w-2xl text-lg text-slate-300">
            Build connected SaaS products, manage content, track careers, and unlock intelligent automation with a high-performance architecture.
          </p>
          <div className="mt-10 flex flex-col gap-4 sm:flex-row">
            <Button>Explore products</Button>
            <Button className="bg-white/10 text-white">Request access</Button>
          </div>
        </motion.div>
      </div>
      <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_top,_rgba(79,140,255,0.18),_transparent_32%)]" />
    </section>
  );
}
