The one action control. Labels are always uppercase and letterspaced — the
`label` type style — because that is the brochure's voice for anything you act
on.

`variant="primary"` is an `accent` fill with `on-accent` text: one per view, on
the thing you most want clicked. `outline` is the everyday choice. `ghost` is for
actions that sit inside dense copy or a card footer.

Three sizes: `sm` inside cards and table rows, `md` everywhere else, `lg` for a
hero's single call to action. `block` makes it full width — use it on mobile
forms only.

Pass `href` and it renders an `<a>`, keeping the same look; a disabled `<a>` gets
`aria-disabled` rather than being silently clickable.

You provide the label text and, for links, the href. Write labels as a verb in
the second person singular — *Pridruži se*, *Preveri urnik* — never *Klikni tukaj*.

The focus ring is `focus` at `stroke-thin` with a 2px offset; on the primary fill
it switches to `on-accent` so it stays visible against the red. Do not remove it.

Never put two primary buttons side by side, never set a button in the marker
face, and never round one past `radius-sm` — pills belong to photo masks.
