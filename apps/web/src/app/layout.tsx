import type { Metadata } from "next";
import Link from "next/link";

import "./globals.css";

export const metadata: Metadata = {
  title: {
    default: "Stonks",
    template: "%s | Stonks",
  },
  description: "A broker simulator for learning portfolio decisions with real market data.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        <div className="shell">
          <header className="topbar">
            <Link className="brand" href="/">
              Stonks
            </Link>
            <nav className="nav" aria-label="Primary navigation">
              <Link href="/how-it-works">How it works</Link>
              <Link href="/instruments">Instruments</Link>
              <Link href="/leaderboard">Leaderboard</Link>
              <Link href="/login">Log in</Link>
            </nav>
          </header>
          {children}
        </div>
      </body>
    </html>
  );
}
