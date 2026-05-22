import { SectionTitle } from '@/components/ui/section-title';
import { ProductsShowcase } from '@/sections/products-showcase';

export default function ProductsPage() {
  return (
    <section className="container py-16">
      <div className="glass-panel p-8 rounded-3xl shadow-glow">
        <SectionTitle title="Products" subtitle="Scalable product experiences for teams, AI, and enterprise workflows." />
        <ProductsShowcase />
      </div>
    </section>
  );
}
