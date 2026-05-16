export const metadata = {
  title: "Dashboard",
};

export default function DashboardPage() {
  return (
    <main>
      <h1>Dashboard</h1>
      <section className="grid">
        <div className="panel">
          <span className="muted">Portfolio value</span>
          <h2>Pending backend summary</h2>
        </div>
        <div className="panel">
          <span className="muted">Daily change</span>
          <h2 className="positive">Calculated by API</h2>
        </div>
        <div className="panel">
          <span className="muted">Market data</span>
          <h2>Freshness tracked</h2>
        </div>
      </section>
    </main>
  );
}
