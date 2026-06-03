# Design 2 — "Cold Fridge"

A minimalist UI concept for FridgeChef's **first release**, themed entirely around the
feeling of a real fridge: a metallic door that swings open on launch, cold-tone colors,
brushed-steel surfaces, and frosty hover/selection states.

## View it

Open `index.html` in any browser (no build step, no dependencies). It's a phone-framed, interactive mockup.

```
open ui-designs/design-2/index.html
```

### Previews

| Door opening | Your Fridge | Your Taste | Alerts | Tab swing |
|---|---|---|---|---|
| ![door](previews/preview-dooropen.png) | ![fridge](previews/preview-fridge.png) | ![taste](previews/preview-taste.png) | ![alerts](previews/preview-bell.png) | ![tabswing](previews/preview-tabswing.png) |

- The fridge **door auto-opens** ~0.7s after load (swings on a left hinge with a cold
  light bloom). Tap the door to close/open it again.
- **Every tab switch** shuts the door and swings it back open to reveal the new shelf —
  a quicker swing than the launch reveal, with the launch branding hidden so it reads as
  a plain metal door. (Tapping the tab you're already on does nothing.)
- Use the **bottom nav** to move between the three first-release surfaces.
- The "Scan my fridge" button, taste cards, and ingredient chips are all interactive.

## How it maps to PLAN.md (first release)

| PLAN item | Where it lives in this design |
|---|---|
| Home page that "feels like a personal fridge" | Door-open animation + shelves with a real shelf line under each |
| Open/closing a door, "cool" feel | `.door` swings on `rotateY` with perspective + `cold-bloom` light |
| Large button to take a photo | Primary "Scan my fridge" button on the home view |
| Manual ingredient input | "＋ Add ingredients manually" secondary button |
| Scrollable trending food items | Horizontal `.trending` carousel |
| Ingredients with canonical name + expiry + tag grouping | Chips show name + expiry (`3d`, soon items tinted); grouped by tag shelves (Produce / Dairy & Protein / Condiments — e.g. sriracha → "Hot Sauce" under Condiments) |
| Nav: "your taste" (fancy/healthy/budget) | **Your Taste** view: 3 selectable cook modes + cuisine fine-tuning |
| Nav: "your fridge" | **Your Fridge** home view |
| Notifications center | **Alerts** view incl. the "you haven't updated your fridge in a bit!" prompt |

## Visual language

- **Cool tones / white / light gray**: white + icy-blue gradients for backgrounds,
  brushed-metal grays (`--metal-1..4`) for the door, cyan/teal (`--cyan`, `--teal`)
  for accents.
- **Cold hover & selection**: chips, cards, and nav items light up with a frosty glow
  (`--glow` + a soft `box-shadow` halo) so interaction "feels cold".
- **Metallic parts**: the door uses layered metal gradients + repeating brushed-steel
  streaks and a chrome handle.
- **Minimal**: lots of whitespace, one primary action per screen, restrained type scale.

## Relationship to the frontend tech stack

The real app (`frontend/`) is **Expo + React Native** with a themed component system
(`ThemedView`, `ThemedText`, `Colors`, `Spacing`). This mockup is intentionally a
plain self-contained HTML file so it's instantly viewable, but it's built to translate
cleanly:

- The cool palette here can drop into `frontend/src/constants/theme.ts` as a new
  `Colors` set (e.g. add `tint`, `glow`, `metal` keys).
- Spacing roughly follows the existing `Spacing` scale (4 / 8 / 16 / 24 / 32).
- The three nav surfaces correspond to expo-router tabs in
  `frontend/src/components/app-tabs.tsx`.
- The door-open reveal maps to the existing `AnimatedSplashOverlay` slot in `_layout.tsx`
  and could be implemented with `react-native-reanimated` (`rotateY` + perspective).
