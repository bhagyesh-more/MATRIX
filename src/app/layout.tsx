import type { Metadata } from 'next';
import '../styles/globals.css';
import { NavBar } from '@/components/ui/nav-bar';
import { Footer } from '@/components/ui/footer';

export const metadata: Metadata = {
  title: 'Matrix — AI-ready enterprise platform',
  description: 'Matrix is a futuristic enterprise ecosystem for SaaS, AI systems, dashboards, and scalable APIs.',
  metadataBase: new URL('https://matrix.example.com'),
  openGraph: {
    title: 'Matrix',
    description: 'Futuristic technology platform for scalable AI and enterprise systems.',
    url: 'https://matrix.example.com',
    siteName: 'Matrix',
    type: 'website'
  },
  robots: {
    index: true,
    follow: true
  }
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-surface text-white min-h-screen">
        <div className="relative overflow-hidden">
          <NavBar />
          <main>{children}</main>
          <Footer />
        </div>
      </body>
    </html>
  );
}
