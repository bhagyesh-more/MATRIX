import { HeroSection } from '@/sections/hero';
import { FeaturesSection } from '@/sections/features';
import { ProductsShowcase } from '@/sections/products-showcase';
import { ServicesSection } from '@/sections/services';
import { RoadmapSection } from '@/sections/roadmap';
import { CtaSection } from '@/sections/cta';

export default function HomePage() {
  return (
    <main>
      <HeroSection />
      <ProductsShowcase />
      <FeaturesSection />
      <ServicesSection />
      <RoadmapSection />
      <CtaSection />
    </main>
  );
}
