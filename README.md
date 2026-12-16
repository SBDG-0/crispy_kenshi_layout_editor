# Kenshi UI Layout Editor

## Description

A browser editor for Kenshi UI modders. Preview `.layout` and `.xml` files, move and resize widgets on a live canvas, or edit their XML without launching the game.

**Editor version:** 0.2.9.6

Permalink to the web editor: http://sbdg-0.github.io/crispy_kenshi_layout_editor/

## Features

- Live layout preview with bundled skins, textures and fonts.
- Multiple layout folders and custom `dependencies_*` sets.
- Dragging, resizing, grid snapping, aspect-ratio lock and fine movement.
- Searchable widget hierarchy with preview visibility and locking.
- Numeric position/size editing, XML editing, undo/redo and multi-selection tools.
- Bundled/opened comparison switching, screenshot reference and dependency tracing.
- Local settings, remembered documents and recoverable unsaved drafts.
- Reviewed saves, external-edit checks and downloadable layout files.

## Use locally

Open [the editor](site/Kenshi_UI_Layout_Editor.html) in desktop Chrome or Edge. Keep its `dependencies` folder beside it. Add a layout folder or open a file; save after reviewing your changes.

Alt + wheel zooms by 5%; Shift gives finer canvas movement; Alt while resizing preserves the aspect ratio. The inspector includes the full shortcut list.

## Local files and browser support

The editor has no file-upload service. Layouts and linked custom dependency folders are read in the visitor's browser after they choose them. The hosted page downloads its bundled assets normally. Browser settings and remembered handles belong to that browser/profile and origin; permission may need reconnecting.

Desktop Chrome or Edge is recommended for directory linking and direct saving. Other browsers may lack these APIs. HTTPS is required for hosted file-system features; GitHub Pages supplies HTTPS.

## Preview limits

This previews layout structure, skins and static text. Game-populated inventory contents, scripts, animations and runtime behavior are not reproduced. Verify final results in Kenshi.

## Assets and permissions

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Bundled game resources and fonts are included from the existing local editor bundle; their public redistribution permissions have not been established here. Review those permissions before publishing the repository or site. No new license is assigned by this setup.

## Repository maintenance

Run these checks from the repository root with Python 3 and Node.js:

```powershell
python scripts/validate.py
node scripts/check-syntax.cjs
```

These check static paths, IDs, dependency bytes and JavaScript syntax; they are not a live-browser or in-game accuracy test.

---

made with ❤️ by SavageBulldogOG
