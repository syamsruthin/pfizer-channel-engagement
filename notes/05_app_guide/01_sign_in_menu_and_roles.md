# 01 · Sign-in, top bar, menu and roles

Code: `pilot/web/src/SignIn.tsx`, `session.ts`, `App.tsx`.

## How to read it in one minute

You pick a person; the menu then shows only the screens that person would use. There is **no password and no
account**. This is a demonstration of who uses what, not security. Anyone can see any screen by pressing
**Switch user**.

## The sign-in screen (`#/signin`)

Title: **"Choose who you are"**. The text under it says sign-in is simulated, there is no password or account, and the
choice is kept in this browser and sent with each request so the run can be traced to a demo user and session.

Each card shows initials, name, role and **"Sees: …"** (the screens in that person's menu). The six demo users, from
`session.ts` (names from `notes/04_domain_onboarding/05_stakeholders.md`):

| Card | Role | Sees (menu order) | Lands on | Why this person |
|---|---|---|---|---|
| Rohan Mehta | Chief Financial Officer | Schemes, Claims, Stock | Scheme outlook | Sponsor; approves any scheme cap exception; sees everything |
| Kavita Rao | Head of Supply Chain | Stock | Stock at risk, all C&Fs | Approves a return to the CDC |
| Arjun Sethi | National Sales Manager | Schemes | Scheme outlook | Approves the quarter-end scheme circular |
| Neha Bansal | Controller, Commercial Finance | Claims | Claims inbox | Owns the claims team and the credit notes |
| Claims executive | Claims executive, Commercial Finance | Claims | Claims inbox | The daily user. The pack names no claims executive, so the card shows the role |
| Subhajit Banerjee | Regional Distribution Manager, East | Stock | Stock at risk, **opened on Kolkata (CF-E01)** | Runs the East C&F; requests returns |

The first screen in a person's menu is where they land. If you opened a link before signing in (for example
`#/claims/EML-010`), you are sent back there after sign-in, but only if that screen is in the person's menu; otherwise
to their landing page.

## The top bar (after sign-in)

| Element | What it does |
|---|---|
| **Sankalp** | Goes to your landing page |
| Menu: **Claims / Schemes / Stock** | Only the areas in your role, in your role's order. The current one is highlighted |
| **Simulation** | Opens the About page (what is real, what is simulated). Also shown before sign-in |
| Your **name** and **role** | Who you are signed in as |
| **Switch user** | Signs out, forgets every result kept in this tab, and returns to the sign-in screen |

## If you open a screen that is not in your menu

You see: *"Schemes is not in the menu for Head of Supply Chain. Switch user to see it. (This is a demo of who uses what,
enforced in the browser only.)"* This is expected. Explain it as role gating shown in the browser only; the server does not check.

## What happens behind sign-in (to explain if asked)

- Signing in makes a random session id (`s-` + 16 characters) and stores `{user, session}` in the browser's local
  storage under `sankalp.demo-session`. If the browser blocks storage (private mode), the app still works until the tab reloads.
- Every request carries two headers, `X-Demo-User` and `X-Session-Id`. The server keeps only short plain values and
  passes them **to the LangSmith trace metadata only**. They never change a result: every person gets the same answer for the same email.
- Results are kept for the life of the tab, so going back to a screen does not run the graph or the model again.
  Switch user clears them, so the next person's runs are traced under their own name.
- "Page not found. Go to your start page." appears for any address the app does not know.

## How to explain it

> "Sign-in is simulated so you can see each person's view in one browser. In production this is the company's single
> sign-on, and the server, not the browser, decides who sees what. Today the name only labels the trace."
