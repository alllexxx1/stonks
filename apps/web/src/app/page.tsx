import Link from "next/link";

export default function LandingPage() {
  return (
    <main>
      <section className="hero">
        <div>
          <h1>Trade the market without risking real capital.</h1>
          <p className="lead">
            Stonks is a broker simulator for Russian and US shares and ETFs, built around
            auditable orders, realistic portfolio accounting, and market-data freshness.
          </p>
          <div style={{ display: "flex", gap: 12, marginTop: 28 }}>
            <Link className="button" href="/register">
              Start simulation
            </Link>
            <Link className="button secondary" href="/how-it-works">
              Learn the model
            </Link>
          </div>
        </div>
        <aside className="panel" aria-label="Example portfolio snapshot">
          <h2>Portfolio snapshot</h2>
          <div className="metrics">
            <div className="metric">
              <span className="muted">Total value</span>
              <strong>1,018,420.50 RUB</strong>
            </div>
            <div className="metric">
              <span className="muted">Day change</span>
              <strong className="positive">+0.84%</strong>
            </div>
            <div className="metric">
              <span className="muted">Audit trail</span>
              <strong>Orders, trades, ledger</strong>
            </div>
          </div>
        </aside>
      </section>
      <section className="grid">
        <div className="panel">
          <h2>Money-safe core</h2>
          <p className="muted">Cash, prices, quantities, and P&amp;L are represented with Decimal-safe backend types.</p>
        </div>
        <div className="panel">
          <h2>Backend execution</h2>
          <p className="muted">Orders execute only through transactional backend services with immutable records.</p>
        </div>
        <div className="panel">
          <h2>Provider-ready data</h2>
          <p className="muted">Market data is normalized behind provider interfaces for Russian and US markets.</p>
        </div>
      </section>
    </main>
  );
}
