# Authentication

Access tokens are short-lived JWTs signed by the backend. They include user ID, token type, issued-at, expiry, token ID, auth session ID, and session token version claims.

Refresh tokens are opaque high-entropy strings. Only SHA-256 hashes are stored in the database. Refreshing rotates the token: the previous token is marked rotated and replaced by a newly hashed token.

If a rotated refresh token is presented again, the system treats it as reuse, records an audit event, revokes the session, and requires login again. Logout revokes the current session. Logout-all-devices revokes every active session for the user.
