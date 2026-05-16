export const metadata = {
  title: "Instrument detail",
};

export default async function InstrumentDetailPage({ params }: { params: Promise<{ symbol: string }> }) {
  const { symbol } = await params;

  return (
    <main>
      <h1>{symbol.toUpperCase()}</h1>
      <section className="grid">
        <div className="panel" style={{ gridColumn: "span 2" }}>
          <h2>Quote chart</h2>
          <p className="muted">Candle data will render here after market-data endpoints are connected.</p>
        </div>
        <div className="panel">
          <h2>Trade ticket</h2>
          <p className="muted">Market buy/sell order form will post idempotent backend orders.</p>
        </div>
      </section>
    </main>
  );
}
