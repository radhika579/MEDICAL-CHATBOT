# Extractable Components

There are no existing UI components to extract.

Planned components after implementation:

## ChatShell

- Source: `templates/index.html`
- Category: layout
- Description: Full viewport messaging interface with header, message stream, composer, and status line.
- Extractable props: none for the initial plain HTML implementation.
- Hardcoded: doctor assistant identity, medical disclaimer, message layout, icon labels, CSS classes.

## MessageBubble

- Source: `static/app.js` and `static/styles.css`
- Category: basic
- Description: User and assistant message bubbles with timestamps and source chips.
- Extractable props: none for the initial plain JavaScript implementation.
- Hardcoded: bubble styling, avatar initials, source chip layout.
