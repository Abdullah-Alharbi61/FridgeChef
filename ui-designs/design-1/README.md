# FridgeChef — Design 1 (First Release)

A clickable, self-contained UI mockup for the **P0 / first-release** scope in
[`PLAN.md`](../../PLAN.md). Open `index.html` via the terminal:
```
open ui-designs/design-1/index.html
```

## What it covers

Mapped directly to the *UI components (first release)* section of the plan:

- **Home page that feels like a personal fridge** — a fridge "door" with a
  handle and shelves of food items (proteins, produce, condiments), each tagged
  with quantity and expiry, giving a cool/chill feel.
- **Large photo button** — "Snap your fridge" CTA that detects ingredients via
  the vision model, plus a secondary "Add by hand" (manual input fallback).
- **Scrollable trending food items** — horizontally swipeable recipe cards that
  surface "you have X / Y items" against current inventory.
- **Nav bar** — Your Fridge · Your Taste · Alerts.
- **Notifications center** — including the planned
  "you haven't updated your fridge in a bit!" re-engagement prompt and
  expiry-based recipe nudges.

## Design system

Colors and spacing mirror the live app stack
(`frontend/src/constants/theme.ts`): the light palette (`background`,
`backgroundElement`, `textSecondary`, link `#3c87f7`) plus a cool "chill" accent
for the fridge metaphor, and the `Spacing` scale (4 / 8 / 16 / 24 / 32 / 64).
This keeps the mockup faithful to the React Native / Expo implementation.
