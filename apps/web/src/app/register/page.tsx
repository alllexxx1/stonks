import Link from "next/link";

import { AuthForm } from "@/components/AuthForm";

export const metadata = {
  title: "Register",
};

export default function RegisterPage() {
  return (
    <main className="panel" style={{ maxWidth: 480 }}>
      <h1>Create account</h1>
      <p className="muted">Start with virtual RUB and USD cash balances.</p>
      <AuthForm mode="register" />
      <p className="muted">
        Already registered? <Link href="/login">Log in</Link>
      </p>
    </main>
  );
}
