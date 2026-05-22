import { Card } from '@/components/ui/card';

const services = [
  { title: 'Cloud API orchestration', description: 'Secure REST endpoints with JWT, OAuth, rate limiting, and Redis caching.' },
  { title: 'Content & product administration', description: 'Flexible CMS tools for blog posts, products, and careers content.' },
  { title: 'Analytics and audit observability', description: 'Event tracking, notifications, and logs for enterprise governance.' }
];

export function ServicesSection() {
  return (
    <section className="container mx-auto py-20">
      <div className="grid gap-6 lg:grid-cols-3">
        {services.map((service) => (
          <Card key={service.title} title={service.title} description={service.description} />
        ))}
      </div>
    </section>
  );
}
