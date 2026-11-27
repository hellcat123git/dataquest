---
name: web-app
description: Scaffolds a polished web front end (Next.js App Router + Tailwind v4 + shadcn/ui + motion) in web/ during the event, wired to the design rules and Playwright screenshot loop. Use when the problem needs a product-style website or landing page rather than (or alongside) the Streamlit data app.
argument-hint: <what the site is for and who uses it>
disable-model-invocation: true
---

# Web app

Site: $ARGUMENTS

Only scaffold at the event (fresh code, rule-compliant). Keep the Streamlit app for data work;
the website can call it or show exported results.

1. **Design plan first** (follow the `frontend-design` skill and `.claude/rules/design.md`): palette
   of 4–6 named hex colours from the subject's world, 2 fonts, ASCII wireframe of the hero and the
   key screen, and the ONE wow interaction. Show it to the user and get a yes.
2. **Scaffold** (Node 20+):
   `npx -y create-next-app@latest web --ts --tailwind --app --eslint --src-dir --import-alias "@/*" --use-npm --disable-git --yes`
   then `cd web && npx -y shadcn@latest init -d && npm i motion`.
   Put the palette and fonts in `src/app/globals.css` under `@theme` (Tailwind v4: no tailwind.config.js).
3. **Optional MCP:** `npx shadcn@latest mcp init --client claude` lets Claude browse and add shadcn
   components accurately. Commit the resulting `.mcp.json` change only if the team wants it.
4. **Build the hero + one real flow** with real data or computed numbers (verified via `make claims`).
   Use shadcn components, then restyle them; don't ship the default look.
5. **Screenshot loop:** `cd web && npm run dev` (background, port 3000), then Playwright screenshots
   at 390px and 1440px. Critique against the design rules, fix, and repeat 2–3 times.
6. **Deploy:** Vercel (`npx vercel` or the Vercel MCP). Add the URL to `HACKATHON.md` and the README.
7. Add `web/` checks to the team flow: `cd web && npm run build && npm run lint` must pass before `/ship`.
