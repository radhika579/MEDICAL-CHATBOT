# Medical RAG Chat Design System

## Product Context

The application is a local medical RAG chatbot. It answers user questions using retrieved passages from a medical encyclopedia PDF stored in FAISS. The UI should feel like a private direct-message conversation with a gentle doctor.

## Tone

- Gentle, plain-spoken, human, and careful.
- The assistant presents itself as a doctor-like guide, not a replacement for real medical care.
- Answers should be calm and direct.

## Layout

- Full viewport chat app, not a marketing landing page.
- Header: compact doctor identity, online/ready status, small medical disclaimer.
- Main area: scrolling conversation with alternating message bubbles.
- Composer: fixed bottom input row with send button and keyboard-friendly textarea.
- Mobile: single column, large tap targets, no overlapping fixed elements.

## Visual Tokens

- Font: `Inter`, `Segoe UI`, `Arial`, sans-serif.
- Page background: `#f5f7f3`.
- Surface: `#ffffff`.
- Muted surface: `#eef5f0`.
- Border: `#d8e2dc`.
- Text: `#17231f`.
- Muted text: `#62706a`.
- Primary teal: `#12766e`.
- Primary teal dark: `#0d5f59`.
- Assistant accent: `#2f8f71`.
- User bubble: `#12766e`.
- User bubble text: `#ffffff`.
- Assistant bubble: `#ffffff`.
- Warning/disclaimer: `#8a6116` on `#fff4d6`.
- Error: `#a33a3a` on `#fff1f1`.
- Radius: `8px` for panels and controls, `18px` for message bubbles.
- Shadow: subtle only, `0 16px 40px rgba(29, 47, 43, 0.08)`.

## Components

- Message bubbles: constrained width, readable line length, timestamps in small muted text.
- Typing indicator: assistant bubble with three pulsing dots.
- Source chips: compact buttons/links under assistant messages showing PDF page metadata.
- Send button: icon-style circle or compact icon+label on wider screens.
- Input: textarea that grows to a few lines, submits with Enter, newline with Shift+Enter.

## Motion

- Message entrance: short opacity/translate transition.
- Typing indicator: three staggered dots.
- Respect `prefers-reduced-motion`.

## Constraints

- No decorative gradient orbs.
- No nested cards.
- No oversized hero treatment.
- The first screen must be the actual chat experience.
