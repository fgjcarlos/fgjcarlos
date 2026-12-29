# Design

World: **a poster of the work.** Flat-colour scenes of machines, water and people, in the paint colours of a fish farm. The page is a person talking; the pictures show what they mean.

## Rules

- **One orange cable.** Every drawing has a cable (`#ff6a2b`) that carries data from a thing to a screen or a person. It is the signature: "useful bridges between machines, data and people".
- **Flat shapes, three tones.** Each material has a base, a shade (`_d`) and a thin highlight (`_l`), as solid shapes. No gradients, blurs or outlines. Light comes from above left. Each picture fills its own ground, so the same file works on GitHub light and dark.
- **Every scene has a place and a use.** Something in front, something behind, and one detail that tells the story: the hand on the open switch, the cracked part the camera frames.
- **Palette.** Sea `#0f6470`, ink `#0b2a33`, sky `#9ed6d1` to `#fbeec4` in flat bands, hills `#5fa79c` and `#2f7f7c`, yellow `#ffc93c`, orange `#ff6a2b`, cream `#f6f7ee`. The full list is `C` in the script. Grounds change per chapter: pale wall, sea, yellow.
- **Words stay in Markdown.** No words inside the drawings. Titles, names and links are real text in GitHub's own font.
- **Chapters.** A heading, one picture 400 wide, two or three short paragraphs. Pictures alternate left and right on desktop and stack on a phone.
- **Phone.** Only the hero has a `-mobile` file, a crop of the same scene. Chapter pictures carry a transparent strip at the bottom, because GitHub removes image margins.
- **Motion.** A pulse runs along the cable and the fish drift. Both stop under `prefers-reduced-motion`.
- **Not here.** Equipment tags, status lamps, state tables, badges, stack tables.

## Source of truth

`scripts/draw_art.py` draws the SVGs in `assets/art/`. Edit the script, not the SVGs. `assets/art/tessera.png` is a real capture (`assets/demos/tessera.png` plus the transparent strip).
