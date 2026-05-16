export const metadata = {
  title: "Settings",
};

export default function SettingsPage() {
  return (
    <main>
      <h1>Settings</h1>
      <div className="panel">
        <h2>Security</h2>
        <p className="muted">Logout-all-devices is backed by session revocation in the API.</p>
        <button className="button" type="button">
          Log out all devices
        </button>
      </div>
    </main>
  );
}
