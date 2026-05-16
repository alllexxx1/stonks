export const metadata = {
  title: "Instruments",
};

export default function InstrumentsPage() {
  return (
    <main>
      <h1>Instrument search</h1>
      <div className="panel">
        <div className="field">
          <label htmlFor="instrument-search">Ticker or name</label>
          <input id="instrument-search" placeholder="SBER, AAPL, FXIT" />
        </div>
        <p className="muted">Search results will use the OpenAPI-generated client once contracts are generated.</p>
      </div>
    </main>
  );
}
