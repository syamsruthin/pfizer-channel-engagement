# 07 · Simulation / About (`#/about`)

Code: `pilot/web/src/About.tsx`. Opened by the **Simulation** link in the top bar, signed in or not.

## How to read it in one minute

It says plainly what in the pilot is real and what is simulated, how sign-in works, and whether the server is up.
Open it first when someone asks "is this live?".

## "What is real and what is simulated"

Subtitle: "A pilot on fictional teaching-case data, as extracted to 30 Sep 2026. It recommends; a named owner decides."

| Real | Simulated, and labelled as such |
|---|---|
| Every rule and recommendation, in plain Python | Sign-in: demo users, no passwords, no accounts |
| File-and-row evidence behind every figure | Mail arrival: the 30-message extract stands in for a mailbox feed |
| The LangGraph graph, run live on request | Decision storage: not built yet; nothing on these screens records a decision |
| The model reading an email, checked in code against the email text | Credit note handoff: nothing is sent |
| Tracing and token counts in LangSmith | Access control: screens are chosen by role in the browser only |

Read each row as a pair: the left is what you can rely on in the demo; the right is what production would add
(source: `production_plan/07_production_simulation_plan.md` §2).

## "Sign-in and roles"

- Signing in picks a demo user and makes a random session id; both are sent with every request as `X-Demo-User` and
  `X-Session-Id`, and the server passes them **to the trace only**; they never change a result.
- **"Role gating is in the browser only."** Anyone can open any screen by switching user. A demonstration of who would use what, not security.
- The list of the six demo users and the screens each sees (same as 01).

## The server line (bottom)

| Text | Meaning |
|---|---|
| Checking the server… | Waiting for `GET /api/health` |
| Server is up. Model key is set. | Everything works |
| Server is up. Model key is not set: email reading will fail. | No `OPENROUTER_API_KEY`. Claim emails will come back **Needs a person** ("could not be read by the model"); register lookups, scheme and stock still work because they use no model for the answer |
| Could not reach the server. | The API is down or unreachable |

Use it as the first check before a demo.
