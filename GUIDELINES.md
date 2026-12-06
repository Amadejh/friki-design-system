# FRIKI brand guidelines

Friki is the student organisation of the Faculty of Computer and Information
Science in Ljubljana, run by students for students. The brand is a terminal
window pulling a face: `>_<`. Everything below keeps that joke straight — dry,
technical furniture with one loud red and one moment of handwriting.

## Voice

Write in Slovenian, in the second person singular. The brochure says *če si se
znašel na FRI-ju*, never *če ste se znašli*. A reader is a classmate, not a
customer.

Say what Friki does, then get out of the way. *Naš cilj je preprost:* is the
whole preamble the brochure allows itself before the point. Keep sentences short
enough to survive being set in caps on a poster.

Warm, never corporate, never ironic at the reader's expense. Jokes are at the
brand's own expense — the mark is a face with its eyes screwed shut.

Headings are uppercase and end in a question or a noun: *Kdo smo?*,
*Kontaktiraj nas*. Body copy is sentence case on screen. The brochure sets body
in caps; that is a print decision and does not carry to the web — caps on screen
belong to `label` and nothing else.

Emoji: at most one, and only where a person is being greeted — *Živjo, bruc! 👋*.
Never as a bullet, never in a heading, never in a button.

Technical words stay in English and stay in `code`: *pull request*, *deploy*,
`npm run dev`. Do not translate them and do not set them in the body face.

## Colour

`surface` dark is the brand's home. Build every page there first and treat the
light theme as the printed-paper exception; the Brucšura cover is dark, the
Survival Guide spread is cream, and both are correct in that order.

Set text in `ink`, secondary copy in `ink-muted`, hints and timestamps in
`ink-faint`. Nothing goes quieter than `ink-faint`.

`accent` is the brand red, exact from the logo files. It clears 3:1 on every
surface but not 4.5:1, so it is for fills, the logo, rules, borders, icons and
display text at 24px and above — **never body copy**. Body copy that has to be
red uses `accent-text`, which is the same red tuned per theme to clear 4.5:1.
Text and icons sitting on a red fill use `on-accent`, which is pure white: the
brand off-white only reaches 4.15:1 on the red and fails.

Hover and pressed states on a red fill go to `accent-strong`. The focus ring is
`focus` at `stroke-thin` with a 2px offset on every interactive element; on a red
fill, switch the ring to `on-accent` so it stays visible.

`border` is decoration only — card edges, dividers, table rules. Anything whose
edge carries meaning, such as an input or an outline button, uses `border-strong`,
which clears 3:1 on all six surfaces.

`screen` is the pale fill inside the mark's frame and inside a Screen panel. It
is the same value in both themes on purpose, so text inside a Screen is always
dark. Do not theme it.

`success`, `warning` and `danger` always carry a word or an icon as well as their
colour. `success` is a teal rather than a green so it never has to be told apart
from the brand red by hue alone, and `danger` deliberately shares `accent-text`'s
value — the red is already the brand's own emphasis, so only the word separates
an error from a point of pride.

## Type

Four faces, each with one job:

`display` sets every heading, always uppercase — `display-xl` once per page,
`display-lg` for sections, `display-md` for cards, `display-sm` for lists. It is
the wordmark's voice, so it stays for structure and never for running text.

`sans` sets everything a person reads: `body-lg` to open a section, `body` for
the rest, `body-sm` where it is dense, `caption` under images in `ink-muted`.
`label` is the one uppercase, letterspaced style — buttons, tags, eyebrows, form
labels, nav. Its letterspacing is not optional; caps without it are a different
brand.

`marker` is the handwriting from the brochure's covers. One or two uses per page
and no more: a cover word in `marker-xl`, a section title in `marker-lg`, an
aside pointing at a photo in `marker-md`. It is lowercase when it is an aside and
uppercase when it is a title. It never sets a button, a label, a form, or
anything longer than a line.

`mono` is the terminal voice: `code` for snippets, `code-sm` for handles and
addresses inline, and `face` for the `>_<` itself when it is typed as texture. A
typed `>_<` is never a substitute for the logo — place the real asset there.

All four are substitutions chosen to match the supplied brochures, not the
brand's real fonts, which did not come with the files: `marker` is Kalam,
`display` is Archivo Black, `sans` is Barlow Condensed, `mono` is JetBrains Mono.
Every one of them carries the Latin Extended range, which is non-negotiable here
— *Brucšura*, *druženja* and *Čatež* all break in a face without č, š and ž, and
several of the obvious marker fonts have exactly that gap. Swap any of them for
the real file when it turns up, and check the diacritics first.

## Layout and shape

Spacing is a 4px step, `space-1` through `space-9`. `space-5` pads a card,
`space-6` separates blocks inside a section, `space-9` separates sections on
desktop. The scale is a convention, not a measured brand value.

Radii are small, because the mark is: its 400px frame turns a 10px corner, which
is 2.5% of its width. `radius-sm` on buttons and inputs, `radius-md` on cards and
panels, `radius-lg` on large panels. `radius-frame` is that 2.5% for anything
that has to scale as the logo does. `radius-pill` exists for photo masks and
avatars — the Survival Guide's circles and arches — and for nothing else. A pill
button is off-brand.

Frames read as drawn lines here, not hairlines: the mark's stroke is 7% of its
width. `stroke-hair` for dividers, `stroke-thin` for inputs and the focus ring,
`stroke-frame` for a Screen panel or a contact icon box, `stroke-heavy` for
section rules.

**There are no shadows in this brand and no shadow tokens.** Separate a raised
surface from the page with `surface-raised` plus a `border` line. If something
still does not read as separate, it needs more space, not elevation.

Red rules are structural, not ornamental: the brochure uses a `stroke-heavy`
`accent` line to open a block and to close one, never between every paragraph.

## The logo

Twelve files under Logos, in four lockups and three tones. Pick the tone by the
ground: `ink` on light, `light` on dark or over photography, `red` on dark only —
the red lockup's `>_<` and its `KI` are brand off-white and vanish on a pale
background.

Clear space on all four sides is the mark's own stroke, one seventh of its width.
Minimum sizes: 24px tall for the mark, 80px wide for the horizontal lockup, 64px
wide for the wordmark.

Never recolour, outline, rotate, stretch or shadow it, never set a gradient
behind it, and never rebuild it from type. The supplied files are raster PNGs;
above roughly 500px, or in print, get vector originals rather than scaling these.

## The faculty mark

FRIKI is the student organisation of the UL Faculty of Computer and Information
Science, and the faculty's own lockup lives under Faculty in four tones. Use it
only to state that relationship — a footer, a corner, the back of a flyer — and
pick the tone by the ground, `ul-fri-lockup-white.png` being the only one for
`surface` dark.

Place it small and quiet. It never sits beside the FRIKI logo at the same size
and the two are never locked up as one mark: FRIKI is an organisation at the
faculty, not a faculty sub-brand. The faculty's red happens to be exactly
`accent`, which is a coincidence and not a licence to treat the two marks as one
family. The faculty's own identity rules govern it, not this system.

## Iconography

**There is no brand icon set in the supplied files.** The brochure draws its
contact icons as glyphs inside a red `stroke-frame` box, so that is what
ContactRow does — ASCII characters in the `mono` face: `@`, `<>`, `>_`. They
belong to the same joke as the mark, which a general-purpose icon library does
not.

Where an ASCII glyph will not carry the meaning, bring in one icon set, use it
everywhere, and add it here. Until then: line icons only, `stroke-frame` weight,
`accent` or `ink`, square-cornered at `radius-xs`, sized in multiples of
`space-2`. Never mix two icon sets, and never mix emoji with icons.

## Imagery

Photographs are of real students at real events, cropped tight enough to see
faces. Mask them into `radius-pill` circles and arches, as the Survival Guide
does, or leave them square at `radius-md` — nothing in between.

Annotate photographs and diagrams with `accent` leader lines at `stroke-heavy`
and short `marker-md` labels. That annotated-map treatment is the brand's one
illustrative device; use it for anything that explains where something is.

Never tint a photograph red, never lay the logo over a busy area of one — put it
on a solid `surface` panel instead.

## Components

The eight components are the brochure's own patterns made reusable, plus what a
site cannot do without. Logo, Screen, SectionHeading, Callout, ContactRow and Tag
are all lifted directly from the spreads. Button and Card are **intentional
additions** — the print pieces have no interactive controls, so these were built
from the brand's shape rules rather than copied, and they are the two places to
look first if something feels off-brand.
