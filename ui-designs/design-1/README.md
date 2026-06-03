# FridgeChef — Design 1 (First Release)

A clickable, self-contained UI mockup for the **P0 / first-release** scope in
[`PLAN.md`](../../PLAN.md). Open `index.html` in any browser — no build step.

## Navigation

Three tabs: **Home · Your Fridge · Profile**

### Home
- **Search** bar for recipes / ingredients.
- **Camera & image inputs** — a large "Snap your fridge" CTA (vision-model
  detection), plus "Upload image" and "Add by hand" (manual fallback).
- **Trending** — horizontally scrollable recipe cards showing "you have X / Y
  items" against current inventory.

### Your Fridge
- The items currently **detected by the vision model** from fridge photos.
- Each item is stored under a single **canonical name**, with the raw detected
  terms shown as aliases — e.g. *Sriracha, Tabasco, Chili Oil → **Hot Sauce***.
- Grouped by category, with quantity and expiry (expiring-soon highlighted).

### Profile
- **Set your taste** — selectable preferences that drive recommendations:
  Cook anything (fancy), Cook healthy, Cook on a budget.
- **Notifications** — including the planned "you haven't updated your fridge in
  a bit!" re-engagement prompt and expiry-based nudges.

## Design system

Colors and spacing mirror the live app stack
(`frontend/src/constants/theme.ts`): the light palette (`background`,
`backgroundElement`, `textSecondary`, link `#3c87f7`) plus a cool "chill" accent
for the fridge metaphor, and the `Spacing` scale (4 / 8 / 16 / 24 / 32 / 64).
This keeps the mockup faithful to the React Native / Expo implementation.
