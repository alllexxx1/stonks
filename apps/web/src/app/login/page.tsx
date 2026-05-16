import Link from "next/link";

import { AuthForm } from "@/components/AuthForm";

export const metadata = {
  title: "Log in",
};

export default function LoginPage() {
  return (
    <main className="panel" style={{ maxWidth: 480 }}>
      <h1>Log in</h1>
      <p className="muted">Access your simulated portfolio and order history.</p>
      <AuthForm mode="login" />
      <p className="muted">
        New here? <Link href="/register">Create an account</Link>
      </p>
    </main>
  );
}
