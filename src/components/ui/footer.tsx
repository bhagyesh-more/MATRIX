export function Footer() {
  return (
    <footer className="border-t border-white/10 py-8 text-slate-400">
      <div className="container mx-auto flex flex-col gap-4 text-sm sm:flex-row sm:justify-between">
        <p>Matrix platform — engineered for AI-ready enterprise products.</p>
        <p>© {new Date().getFullYear()} Matrix. All rights reserved.</p>
      </div>
    </footer>
  );
}
