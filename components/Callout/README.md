The brochure's red emphasis paragraph — the sentence set apart from the copy
around it — plus the three status tones a site needs.

`tone="accent"` is the brand one: the line you would have printed in red. Use it
for a promise or a point of pride, at most once per page. `success`, `warning`
and `danger` are for state.

Every Callout prints a word above its body — *Pomembno*, *Opravljeno*, *Pozor*,
*Napaka* by default, overridable with `title`. **Never remove it.** The brand red
is already both the accent and the error colour, and `success` is a teal rather
than a green precisely so it is not told apart from red by hue; the word is what
actually carries the meaning. `warning` and `danger` also render with
`role="alert"`.

You provide the body copy as children, and a `title` when the default word is
wrong for the context.

Do not stack more than two in a row, and do not put a Callout inside a Card — the
left bar reads as a second, competing frame.
