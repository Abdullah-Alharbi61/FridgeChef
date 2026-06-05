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

| Door opening | Home | Your Fridge | Profile | Tab swing |
|---|---|---|---|---|
| ![door](previews/preview-dooropen.png) | ![home](previews/preview-home.png) | ![fridge](previews/preview-fridge.png) | ![profile](previews/preview-profile.png) | ![tabswing](previews/preview-tabswing.png) |

- The fridge **door auto-opens** ~0.7s after load (swings on a left hinge with a cold
  light bloom). Tap the door to close/open it again.
- **Every tab switch** snaps the door shut, swaps the view behind it, then swings it back
  open to reveal the new shelf (only the opening half is animated). Tapping the tab you're
  already on does nothing.
- The "Scan my fridge" button, input options, taste cards, and ingredient chips are all
  interactive.

## Navigation

Three tabs: **Home · Your Fridge · Profile**

- **Home** — camera + image inputs ("Scan my fridge", upload image, add manually), a
  search bar, and scrollable trending / quick-pick recipes.
- **Your Fridge** — ingredients detected by the vision model on your fridge photos,
  grouped by **canonical name** (e.g. tabasco / sriracha / chili oil → **Hot Sauce**),
  with expiry per item.
- **Profile** — notifications center (incl. the "you haven't updated your fridge in a
  bit!" prompt) plus "Your taste" preferences (cook anything / healthy / on a budget) and
  cuisine & diet tags.

## How it maps to PLAN.md (first release)

| PLAN item | Where it lives in this design |
|---|---|
| Home page that "feels like a personal fridge" | Door-open animation + brushed-metal door |
| Open/closing a door, "cool" feel | `.door` swings on `rotateY` with perspective + `cold-bloom` light |
| Large button to take a photo | Primary "Scan my fridge" button on **Home** |
| Image + manual ingredient input | "Upload image" and "Add manually" options on **Home** |
| Scrollable trending food items | Horizontal `.trending` carousels on **Home** |
| Ingredients with canonical name + expiry + tag grouping | **Your Fridge** shelves (Produce / Dairy & Protein / Condiments); chips show canonical name + expiry, with detected variants (sriracha · chili oil · tabasco → Hot Sauce) |
| Nav: "your taste" (fancy/healthy/budget) | **Profile** → 3 selectable cook modes + cuisine/diet tags |
| Notifications center | **Profile** → notifications incl. the "you haven't updated your fridge in a bit!" prompt |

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
