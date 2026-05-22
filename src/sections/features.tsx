import { Card } from '@/components/ui/card';

const features = [
  { title: 'AI-ready architecture', description: 'Designed for chatbot, semantic search, and automation services with clean API boundaries.' },
  { title: 'Role-based governance', description: 'Super Admin, Admin, Product Manager, Content Manager, Recruiter, and Team Member roles.' },
  { title: 'Enterprise analytics', description: 'Dashboard surfaces conversions, product signals, and user activity in a centralized view.' }
];

export function FeaturesSection() {
  return (
    <section className="container mx-auto py-20">
      <div className="grid gap-8 lg:grid-cols-3">
        {features.map((feature) => (
          <Card key={feature.title} title={feature.title} description={feature.description} />
        ))}
      </div>
    </section>
  );
}
