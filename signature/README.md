# Email signature

A professional Gmail signature with the ant-on-chip logo.

![Logo](../images/logo-chip-128.png)

## Use it

1. Download [`professional-signature.html`](professional-signature.html) and open it in a browser.
2. Fill in name, role, email, phone and links. Empty fields are left out.
3. Click **Copy signature**.
4. In Gmail: Settings → See all settings → General → Signature. Paste, then click **Save changes**.

Gmail keeps the formatting because the signature is pasted as rich text.

## How it is built

- **Email-safe HTML:** a two-cell `<table>` layout with inline styles only. Gmail strips `<style>` blocks and classes from signatures.
- **Font stacks:** Roboto / Segoe UI / Helvetica / Arial for text, JetBrains Mono / Consolas / Courier New for the tagline.
- **Links:** `mailto:` for email, `tel:` for phone, `https://` for website, GitHub, LinkedIn, YouTube and X.
- **Logo:** loaded from
  `https://raw.githubusercontent.com/Kataglyphis/kataglyphis/develop/images/logo-chip-128.png`.
  Do not move or rename this file, or the logo disappears from every email already sent.
- **Builder page:** vanilla JavaScript renders the signature from the form and copies it as rich text.
  If the logo cannot be loaded from GitHub, the page shows an embedded preview copy and a warning.

## Light and dark mode

Gmail does not support `prefers-color-scheme`, so the signature cannot switch by itself.
Instead it uses colors that still read well when Gmail's mobile apps recolor emails in dark mode,
and the logo carries its own dark badge with a light edge, so it looks the same everywhere.

## Logo files

| File | Use |
|---|---|
| `images/logo-chip.svg` | Source |
| `images/logo-chip-128.png` | Signature (shown at 72 px) |
| `images/logo-chip-512.png` | README, avatars, slides |
