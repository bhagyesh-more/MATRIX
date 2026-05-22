import Link from 'next/link';

const navItems = [
  { label: 'Home', href: '/' },
  { label: 'About', href: '/about' },
  { label: 'Products', href: '/products' },
  { label: 'Blog', href: '/blog' },
  { label: 'Careers', href: '/careers' },
  { label: 'Dashboard', href: '/dashboard' }
];

export function NavBar() {
  return (
    <nav className="container mx-auto flex items-center justify-between py-6">
      <Link href="/" className="text-xl font-display font-semibold tracking-tight text-white">
        Matrix
      </Link>
      <div className="hidden items-center gap-8 md:flex">
        {navItems.map((item) => (
          <Link key={item.href} href={item.href} className="text-sm text-slate-300 transition hover:text-white">
            {item.label}
          </Link>
        ))}
      </div>
    </nav>
  );
}
