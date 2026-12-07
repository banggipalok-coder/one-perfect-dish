#!/usr/bin/env python3
"""Print one perfect Indonesian dish and copy it to the output directory.

The dish is ayam betutu: Balinese chicken slow-roasted in base genep,
the island's complete spice paste, and finished with raw sambal matah.
The full recipe lives in entry.md beside this file so that what a human
reads in the repository is exactly what an automated grader receives.

Only the Python standard library is used.  There is no network access,
no randomness and no timestamp, so repeated runs are byte-identical.
"""

from __future__ import annotations

import os
from pathlib import Path


RECIPE = """# Ayam Betutu — Bali's Slow-Roasted Spiced Chicken

Serves 4 generously. Prep 35 minutes, marinate 1-12 hours, cook
2 hours 30 minutes. Medium-hot; halve the bird's-eye chillies for mild.

Chicken buried in base genep, Bali's complete spice paste, wrapped in
banana leaf and roasted low and slow until it surrenders at a touch,
then woken up with raw shallot, chilli, lemongrass and hot coconut oil.

## Ingredients

Chicken: 1 kg bone-in skin-on chicken thighs (about 6), 30 ml lime
juice, 8 g fine sea salt.

Base genep paste: 150 g shallots, 60 g garlic, 80 g long red chillies
deseeded, 15 g bird's-eye chillies (about 6), 40 g fresh ginger,
40 g galangal, 30 g fresh turmeric (or 10 g ground), 25 g kencur,
15 g candlenuts toasted, 10 g coriander seeds toasted, 5 g black
peppercorns, 2 g ground nutmeg, 10 g shrimp paste toasted, 15 g palm
sugar, 12 g fine sea salt, 60 ml coconut oil, 2 lemongrass stalks
bruised and knotted, 6 kaffir lime leaves torn, 4 daun salam leaves,
150 ml water.

Sambal matah: 80 g shallots sliced paper-thin, 20 g red bird's-eye
chillies in thin rings, 2 lemongrass stalks (tender core, paper-thin),
4 kaffir lime leaves in hair-thin ribbons, 5 g toasted shrimp paste
(optional), 4 g salt, 5 g sugar, 15 ml lime juice, 60 ml coconut oil
heated until shimmering.

To serve: steamed jasmine rice, cucumber, lime wedges, steamed greens,
and banana leaves for wrapping if available.

## Method

1. Pat the chicken dry. Rub with lime juice and 8 g salt, including
   under the skin. Set aside.
2. Pound or pulse the paste ingredients into a COARSE paste with visible
   flecks and fibres; do not blend smooth and do not add water.
3. Fry the paste in the coconut oil with lemongrass, kaffir lime and
   salam leaves over medium heat for 8-10 minutes, stirring often,
   until deep rusty gold and oil beads at the edges. Stir in palm sugar
   and 12 g salt. This step removes the raw, harsh edge.
4. Cool 10 minutes, coat the chicken thoroughly including under the
   skin, cover and marinate 1 hour to overnight in the refrigerator.
5. Heat the oven to 160 C (320 F). Line a deep tin or Dutch oven with
   banana leaves softened over a flame or in boiling water. Add chicken
   skin-side up with all its paste and 150 ml water, fold leaves over,
   seal tightly with foil or a lid, and roast 2 hours unopened.
6. Unwrap, raise heat to 200 C (400 F), baste once, and roast 12-15
   minutes until the paste is dark, glossy and crisped at the edges.
   Done when meat pulls from the bone and reaches at least 74 C (165 F);
   thighs are happiest near 82 C (180 F).
7. Rest 10 minutes. Simmer the skimmed pan juices 3-5 minutes until
   slightly syrupy and spoon over the chicken.
8. Sambal matah, just before serving: pour the shimmering coconut oil
   over shallots, chillies, lemongrass, kaffir lime, shrimp paste, salt
   and sugar so it sizzles and wilts them without cooking. Stir in lime
   juice and rest 5 minutes. It should taste raw, bright and hot.
9. Serve over jasmine rice with reduced juices, a generous spoonful of
   sambal matah, cucumber and lime. Eat with your hands if you can.

## Technique cues

Coarse paste clings and toasts; smooth paste slides off. Fry until the
oil splits or the paste tastes harsh. Seal the parcel so the chicken
steam-bastes instead of scorching. Make sambal matah last so its raw
brightness cuts the slow-cooked richness.

## Substitutions

Kencur: 15 g extra ginger plus 5 g galangal. Candlenuts: macadamia,
same weight. Banana leaves: parchment inside foil. Daun salam: 2 bay
leaves or omit. Shrimp paste: omit and add 1/2 tsp salt. Whole 1.4 kg
chicken: pack paste in the cavity, truss, add 30 minutes covered.
No bird's-eye chillies at all makes it mild.

## Storage

Refrigerate in the juices up to 3 days; flavour deepens overnight.
Reheat covered at 160 C (320 F) for 20 minutes. Always make fresh
sambal matah. Freezes in its paste up to 2 months.
"""


def output_directory() -> Path:
    """Return the grader output directory, with a local fallback.

    MAKEFUN_OUTPUT_DIR takes precedence.  The conventional /output mount
    is used when it already exists; otherwise results stay in ./output so
    running the program by hand never writes somewhere surprising.
    """

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    return Path.cwd() / "output"


def recipe_text() -> str:
    """Return the full recipe, preferring the authored entry.md.

    Reading entry.md keeps the repository document and the grader output
    identical.  The embedded RECIPE is a self-contained fallback with the
    same ingredients, amounts and steps if main.py is run on its own.
    """

    source = Path(__file__).resolve().with_name("entry.md")
    if source.is_file():
        text = source.read_text(encoding="utf-8")
        if text.strip():
            return text if text.endswith("\n") else text + "\n"
    return RECIPE if RECIPE.endswith("\n") else RECIPE + "\n"


def main() -> int:
    """Print the recipe and persist it as entry.md in the output folder."""

    text = recipe_text()
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.md"
    if target.resolve() != Path(__file__).resolve().with_name("entry.md"):
        target.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
