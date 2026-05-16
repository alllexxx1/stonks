"use client";

import { useState } from "react";

import { apiRequest } from "@/lib/api/client";

type AuthMode = "login" | "register";

type TokenPair = {
  access_token: string;
  refresh_token: string;
  token_type: "bearer";
  expires_in: number;
};

export function AuthForm({ mode }: { mode: AuthMode }) {
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  async function submit(formData: FormData) {
    setError(null);
    setSuccess(null);
    const endpoint = mode === "login" ? "/auth/login" : "/auth/register";
    const body =
      mode === "login"
        ? {
            email: formData.get("email"),
            password: formData.get("password"),
          }
        : {
            email: formData.get("email"),
            password: formData.get("password"),
            display_name: formData.get("displayName"),
          };

    try {
      await apiRequest<TokenPair>(endpoint, { method: "POST", body });
      setSuccess("Authenticated. Secure cookie storage will be wired in the auth UI slice.");
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Request failed");
    }
  }

  return (
    <form className="form" action={submit}>
      <div className="field">
        <label htmlFor="email">Email</label>
        <input id="email" name="email" type="email" required />
      </div>
      {mode === "register" ? (
        <div className="field">
          <label htmlFor="displayName">Display name</label>
          <input id="displayName" name="displayName" type="text" minLength={2} required />
        </div>
      ) : null}
      <div className="field">
        <label htmlFor="password">Password</label>
        <input id="password" name="password" type="password" minLength={mode === "register" ? 12 : 1} required />
      </div>
      <button className="button" type="submit">
        {mode === "login" ? "Log in" : "Create account"}
      </button>
      {error ? <p className="negative">{error}</p> : null}
      {success ? <p className="positive">{success}</p> : null}
    </form>
  );
}
