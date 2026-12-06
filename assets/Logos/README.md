# Logos

The FRIKI mark is a terminal window with a `>_<` face in it. Twelve files: four
lockups — `mark`, `lockup-horizontal`, `lockup-stacked`, `wordmark` — in three
tones.

**Pick the tone by the ground you are placing it on, not by taste.**

- `*-ink.png` — everything in `ink` (`#1a1a1a`). The only tone for light grounds:
  `surface` light, white paper, a pale photograph.
- `*-light.png` — everything in the brand off-white (`#f5f5f5`). For dark grounds
  and busy photographs. Use it whenever red would compete with the image.
- `*-red.png` — frame and `FRI` in `accent` (`#e03127`), the `>_<` face and `KI`
  in the brand off-white. **Dark grounds only.** The off-white parts vanish on a
  pale background, so this tone breaks on `surface` light. This is the tone the
  Brucšura cover uses and the default on `surface` dark.
- `friki-mark-accent.png` — the mark as a SINGLE ink in `accent`: frame and
  `>_<` face both `#e03127`, no off-white anywhere. It exists for the places the
  three tones above cannot serve — a watermark, a pattern, a stamp, anything
  where the mark must read as one flat shape in the brand red on a light ground.
  It is a fourth tone of the supplied mark, not a recolouring you may repeat:
  do not generate further tones by tinting a file. Set it at low opacity when it
  sits behind text, and never use it where a normal lockup would do.

The mark is 4:3. Its frame is 7% of its width thick with a corner at 2.5% of its
width — `stroke-frame` and `radius-frame`. Reproduce it from these files; never
redraw it, and never rebuild it from the `face` type style. The `>_<` set in
`face` is a texture for screens and bullets, not the logo.

Clear space on all four sides is the height of the mark's frame stroke — one
seventh of the mark's width. Minimum size: 24px tall for `mark`, 80px wide for
`lockup-horizontal`, 64px wide for `wordmark`.

Never recolour, outline, rotate, stretch, add a shadow to, or place a gradient
behind any of these. If none of the three tones survives the ground, put a solid
`surface` panel behind the logo and use the tone that fits the panel.

These are raster PNGs at the sizes supplied. Ask the committee for vector
originals before using the mark in print or above roughly 500px.
