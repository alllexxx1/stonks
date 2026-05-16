export const metadata = {
  title: "Portfolio",
};

export default function PortfolioPage() {
  return (
    <main>
      <h1>Portfolio</h1>
      <div className="panel">
        <table className="table">
          <thead>
            <tr>
              <th>Instrument</th>
              <th>Quantity</th>
              <th>Average price</th>
              <th>P&amp;L</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td colSpan={4} className="muted">
                Positions will load from the portfolio API.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
  );
}
