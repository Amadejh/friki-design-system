A flat panel on `surface-raised` with a `border` hairline. The brand has no
shadows — separation comes from the line, never from elevation.

`eyebrow` is the small red `label` above the title: a category, a date, a
section. `title` is set in `display-md`, uppercase. Children are the body copy in
`ink-muted`. `media` renders full-bleed above the body; pass an `<img>` you have
sized yourself.

Pass `href` and the whole card becomes one link with a red border on hover — then
do not put a Button inside it, since a link inside a link is not reachable by
keyboard. A card without `href` may hold a `ghost` Button in its body.

You provide the eyebrow, title, copy and any media. The card sets no width; the
grid around it does.

Keep cards in a row the same shape. Do not add a coloured left border to a card —
that pattern belongs to Callout and nowhere else.
