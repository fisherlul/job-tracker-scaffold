# Milestone 2 notes

## Auth design
- Passwords: argon2id (`argon2-cffi`), never stored or returned in plain text.
- Login returns a JWT in the JSON body (for API clients and Swagger's Authorize button) **and** sets it as an
  httpOnly, SameSite=Lax cookie (used by the browser app, so JavaScript never touches the token).
- `get_current_user` accepts `Authorization: Bearer <token>` first, then the cookie.
- Unknown email and wrong password return the same 401, and both run an argon2 verification (no user enumeration).
- Registration lowercases/strips emails; a duplicate gives 409 (also handled when two requests race).

## Known limits (good topics for later)
- Cookie auth works because frontend and API are both on `localhost` (same site). In production use one
  parent domain (app.example.com + api.example.com) or proxy the API under the frontend's domain, and set
  `COOKIE_SECURE=true`.
- No CSRF token yet: SameSite=Lax blocks cross-site POSTs, which is enough for this app; revisit if you add GET
  endpoints that change state.
- No rate limiting on /auth/login yet (add in M7).
- Open the app at `http://localhost:3000`, not `127.0.0.1`, or CORS/cookies won't match.

## Tests
Tests need the migration applied; each test runs in a transaction that is rolled back.

    make migrate && make test
