import { Card } from '@/components/ui/card';

const products = [
  { name: 'Matrix Core', summary: 'API-first admin and user platform for modular SaaS products.', status: 'Stable' },
  { name: 'Matrix CMS', summary: 'Blog and content management with SEO-first capabilities.', status: 'Beta' },
  { name: 'Matrix Careers', summary: 'Applicant tracking and recruiting workflows with resume upload support.', status: 'Preview' }
];

export function ProductsShowcase() {
  return (
    <section className="py-20">
      <div className="container mx-auto space-y-8">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-sm uppercase tracking-[0.3em] text-accent">Products</p>
            <h2 className="mt-3 text-3xl font-display font-semibold text-white">Built to scale across teams and use cases.</h2>
          </div>
        </div>
        <div className="grid gap-6 lg:grid-cols-3">
          {products.map((product) => (
            <div key={product.name} className="glass-panel rounded-3xl border border-white/10 p-6 shadow-glow">
              <div className="mb-4 flex items-center justify-between gap-3">
                <h3 className="text-xl font-semibold text-white">{product.name}</h3>
                <span className="rounded-full bg-white/10 px-3 py-1 text-xs uppercase tracking-[0.24em] text-slate-300">{product.status}</span>
              </div>
              <p className="text-slate-300">{product.summary}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
