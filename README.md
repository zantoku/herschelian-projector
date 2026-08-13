# Herschelian Solar Projector

A filterless, projection-only solar telescope built from a Newtonian primary
mirror, carbon rod rails, and 3D-printed parts — designed and built in one day
for the partial solar eclipse of 2026-08-12, and used that evening in the field.

![Projected crescent sun during the 2026 eclipse](docs/eclipse-projection.jpg)

## ⚠️ Safety first

This instrument uses **no solar filter**. It is safe *only* because of its
geometry, and only when used as designed:

- The off-axis aperture mask **must be fitted before the mirror ever faces the
  sun**. The unmasked mirror concentrates ~14 W — an instant fire and eye hazard.
- **Projection viewing only.** Never put an eye anywhere in the beam, anywhere,
  ever. A 90%-eclipsed sun is *not* eye-safe.
- Never leave the rig pointed at the sun unattended. Keep hands, hair, and
  camera sensors out of the converging beam. Brief your spectators.

Build and use at your own risk.

## How it works

Sunlight passes over the top of the screen and through a 50 mm off-axis mask
onto the primary mirror, which is tilted 4° (Herschel's trick — the tilt is
built into the printed mirror cell). The reflected cone exits below the
incoming light, where a Barlow lens riding a friction slider projects a bright
2–5 cm solar image onto a shaded card. No tube, no diagonal, no eyepiece, no
filter; sunspots and eclipse phases are crisp, and a whole crowd can watch at
once.

![Printed parts in FreeCAD](docs/freecad-parts.png)

## Bill of materials

- Newtonian primary mirror (designed around Ø133.6 mm, f≈1100 mm — see below
  for other sizes; spherical mirrors work too at this f-ratio)
- Barlow lens, any 1.25" (2× is the sweet spot; the V-block takes any barrel)
- 2× carbon tube Ø10×1000 mm + 2× Ø8×1000 mm (Ø8 telescopes inside Ø10 as a
  rail extension for long focal lengths)
- Photo tripod; the printed block has a Manfrotto-style QR dovetail
  (a 1/4"-20 nut-trap variant is available in the generator)
- White card ~150×150 mm, binder clips, rubber bands, glue
- ~450 g of filament — PETG for mask and cell (they sit in the sun), PLA fine
  for the rest; no supports needed on any part

## Printed parts

`stl/` contains the as-built configuration. All parts print support-free.
The Barlow slider and tripod block are two-piece clamshells: rubber bands over
the end cleats set the rail friction, so they slide for focusing but hold
position at any rig tilt.

The screen shade hood and the opaque back panel are **paper**, not printed:
open `hood-pattern.html` in a browser and print at 100% on cardstock (a 100 mm
calibration bar is on every page).

## Other mirrors: the parametric generator

Every part regenerates from your measurements. Edit the `PARAMS` block in
`generator.py` (mirror diameter, thickness, focal length, rod sizes, Barlow
barrel, tilt) and run:

```
freecadcmd generator.py
```

STLs are rebuilt into `stl/`. The generator picks the rail architecture for
your focal length (single rails below ~850 mm FL, telescoped extension above),
sizes every bore, and warns if your focal length is too short for the default
4° tilt. **Measure your mirror's focal length by projecting the sun** — the
markings on the back of the glass are not reliable (ours wasn't).

Build notes, measured optics, stations, and the full design rationale are in
[PLAN.md](PLAN.md).

## License

[CC BY-NC-SA 4.0](LICENSE) — share and adapt with attribution, non-commercially,
under the same license.
