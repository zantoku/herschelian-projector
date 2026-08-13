# Eclipse Projector — Barlow-only Herschelian build

**Goal:** Safe, filterless, projection-only solar viewer for today's partial eclipse
(2026-08-12). Reflected image on a screen — **no direct observation, ever.**

**Eclipse window (Germany, CEST):** first contact ~19:15–19:30 · maximum ~20:00–20:15
(~80% east, up to ~90% southwest) · sun sets ~21:00 mid-eclipse.
Sun altitude at maximum is only a few degrees → **need a clear WNW horizon**
(hill, rooftop, upper-floor window). Rig must work pointed nearly horizontally.

---

## Measured hardware

| Parameter | Value |
|---|---|
| Mirror | parabolic, **Ø 133.6 mm**, edge thickness **14 mm** |
| Focal length | **FL ≈ 1100 mm** (f/8.2) — measured by sun projection (sharp ~15 mm disc at ~110 cm, 50 mm cardboard mask). The "R 1600" marking does not match either R or FL; trust the measurement. |
| Carbon tubes | 2× Ø10 mm + 2× Ø8 mm, each 1000 mm. **Rails = 10 mm tubes with the 8 mm tubes glued inside as extensions** (~300–400 mm overlap; they telescope snugly). Joint at ~1000 mm from the mirror; 8 mm section carries the Barlow and screen. |
| Barlow | held in a printed V-block + rubber bands → barrel diameter uncritical (sized for 1.25"; shim smaller barrels up to center height) |

## Optical design

Herschelian projector — no tube, no diagonal, no eyepiece:

```
sun ──────────────►  [off-axis mask, 50 mm hole]
                     [Ø133.6 parabolic mirror, tilted 4°]
        ◄──────────  reflected cone exits 8° to the side
   [Barlow slider]   ~1035 mm from mirror (just inside the 1100 mm focus)
   [screen]          ~1235 mm from mirror, white card on frame
```

- **Off-axis 50 mm mask:** cuts collected power from ~14 W to ~2 W (safe for the
  Barlow's cemented doublet and the screen); the off-axis sub-aperture at f/22 is
  optically clean despite the tilt. Hole center 37 mm off axis (edge ~5 mm inside
  the mirror rim). 40 mm reducer ring as heat step-down.
- **4° tilt** (built into the cell's angled rod bores): reflected beam leaves at 8°
  to the sunlight, lateral focus offset ≈ 153 mm at 1100 mm — hardware and its
  shadows all clear the mask hole (rods sit 78 mm below the optical axis, screen
  shadow clears the hole comfortably).
- **Barlow projection:** amplification `A = f_b/(f_b − a)`, `a` = distance inside
  prime focus. Fix screen, slide Barlow until sharp → ~3× in practice. The Barlow
  must sit within its own focal length inside focus → usable zone ~1000–1100 mm
  from the mirror, exactly the 8 mm extension section.
- **Image size:** prime image = FL/107 ≈ **10.3 mm**; ×3 ≈ **3.1 cm disk**.
  Positions for 3× with a typical 2× Barlow: Barlow ~1035 mm, screen ~1235 mm
  from the mirror. Tune empirically.

### Geometry constants (all printed parts agree on these)

| Constant | Value |
|---|---|
| Rail spacing (center–center) | 60 mm |
| Optical axis height above rail-axis plane | **78 mm** |
| Rail bore in cell bosses | Ø10.2 (snug, glue/tape) — leaning 4° |
| Rail bore, tripod block | Ø10.4 (slides on the 10 mm section) |
| Rail bore, Barlow slider + screen frame | **Ø8.4** (they ride the 8 mm extension) |
| Cell cup: ID 134.4, OD 142.4, ring height 16 (= t 14 + 2) | |
| Mask skirt: ID 143.0, OD 147.8, two bottom notches clear the cell bosses | |

## Printed parts (order = print priority)

1. **Off-axis mask / lid** — doubles as the mirror retainer: face plate with 50 mm
   hole, 1 mm contact ring pressing only the outer ~2.5 mm of the mirror rim (never
   the coated center), skirt slides over the cell cup. Install with the hole on the
   side the cell's rod bores lean *away* from.
2. **40 mm reducer ring** — drops into the 50 mm hole.
3. **Barlow V-slider** — two-piece clamshell split through the rail-channel
   plane (1 mm skimmed off each mating face → ~2 mm squeeze range), registration
   pins, V-notched cleat bars (>====<) on the end faces for rubber-band preload: bands set the
   sliding friction, so it holds position at any rig tilt but still slides for
   focusing. Top half carries the 90° V-groove tower (barrel axis 78 mm above
   rails) with its own band notches.
4. **Screen frame** — flat plate ~170×160 mm on rail bosses, screen center 78 mm
   above rails. White card attaches with binder clips.
4b. **Screen hood + back panel** — cardstock, from the 1:1 A4 template
   `hood-pattern.html` (print at 100%, verify the 100 mm bar). Hood: four
   trapezoid walls, 80 mm deep, 10° taper, corners taped, fold-out flanges
   clamped by the binder clips. Back panel: opaque card closing the frame
   window so sunlight can't bleed through the translucent screen card from
   behind; notched for the rail bosses, same clip stack. Shallow and
   wide-mouthed on purpose: the card never sees direct sun in this geometry,
   so the hood only blocks sky glow and ground bounce — a deep tunnel would
   hide the image from spectators standing off-axis. (A 3D-printable variant
   exists as `stl/ScreenHood.stl` but the paper one is ~6× lighter.)
5. **Mirror cell** — back plate with cup ring (mirror sits in it, mask lid retains)
   and two Ø16 bosses at (±30, −78) with the **4° bores** that create the tilt.
6. **Tripod block** — same two-piece clamshell as the Barlow slider (pins,
   band posts, 1 mm per face relief); top half carries the quick-release
   dovetail bar (straight sides 41.5 mm, wedge flanks 35→41.5 mm over 8.5 mm,
   matching the tripod head's QR clamp). Positioned near the cell (center of
   gravity). Note: rides the Ø10 mm rail section, Ø10.4 channels.

Non-printed: rods, photo tripod, white card + binder clips, rubber bands,
felt/cardboard shims for the mirror.

## Assembly & operating procedure

1. Assemble indoors. Mask on the mirror **before** it ever faces the sun.
2. First light in the afternoon (higher sun = more heat: good stress test, keep
   exposures short). Aim by minimizing the rig's shadow — **never sight along it.**
3. Slide the Barlow to focus. Image too small → screen back + refocus; too dim →
   screen closer.
4. Touch-check Barlow and screen every few minutes; swing off the sun between
   sessions. Barlow more than warm → 40 mm reducer in.
5. Track by nudging the tripod head — sun drifts its own diameter every ~2 min.

## Safety (non-negotiable)

- Projection only. No eye near the Barlow or anywhere in the beam, at any time.
  A 90%-covered sun is **not** eye-safe.
- Never point the unmasked mirror at the sun, even for a moment.
- Keep hands/hair/phone sensors out of the converging beam.
- Never leave the rig pointed at the sun unattended.
- Spectators look at the screen, nothing else. Brief them first; watch the kids.

## Timeline today

- **Morning:** ~~measurements~~ ~~FreeCAD MCP~~ → CAD all six parts, export STLs
- **Midday:** print (mask + sliders first, cell plate is the long print)
- **~17:00–18:30:** assemble, first light, focus practice
- **18:45:** on station at the WNW-horizon site, aligned and focused
- **19:15–21:00:** eclipse — max ~20:00–20:15

## CAD status

FreeCAD MCP connected (neka-nat/freecad-mcp; RPC addon must be running inside
FreeCAD). Model: `~/work/eclipse/projector.FCStd`, parts laid out side by side,
STL exports in `~/work/eclipse/stl/`.
