# Changelog

## 0.2.9.6 — 2026-12-14

- Add a persistent **Small handles** checkbox beside **Show hidden**. It reduces move and resize handles to 10 × 10 screen pixels and places them outside the selection outline with a small gap. Uncheck it to restore the original handles. Applies to both layouts and XML resources.
- Make both move and resize handles square in general: default handles are 18 × 18 pixels, compact handles are 10 × 10 pixels, with square corners. Override the general button minimum height that previously stretched the handles.
- Place the move handle outside the left side, aligned with the outline's top edge, and the resize handle outside the right side, aligned with its bottom edge, matching the supplied green-box reference. Applies to both handle sizes.
- Add half a viewport of scrollable dotted padding on every side of the canvas (at least 80 pixels), so edge elements can be centered and outside handles remain accessible.
- Add Alt + left-drag canvas panning with a grabbing hand cursor. Panning takes priority over element movement, works over the canvas and its padding, and leaves XML unchanged. Alt + wheel zoom remains available.
- Add Alt + Ctrl + wheel fast zoom (50 percentage points per step). Alt + wheel keeps its existing 5-point speed; both preserve pointer anchoring and the existing zoom limits.
- Open and browse `.xml` documents alongside `.layout` files, including bundled `kenshi_skins.xml`, `kenshi_templates.xml` and `kenshi_fonts.xml`.
- Keep the existing interface, canvas, inspector, XML editor, file switching, draft recovery and save workflow.
- Browse resource elements in the existing hierarchy. Select a skin resource to preview its assembled pieces; select a BasisSkin to edit its assembled bounds. Select a State to edit its texture-source rectangle on the same canvas. Select a template to edit its widgets.
- Use the existing drag, resize, snapping, numeric geometry, keyboard nudge, multi-selection, undo and redo controls for resource rectangles. Source offsets and assembled offsets stay independent.
- Duplicate and delete XML elements with undo support. Review resource XML changes before saving and preserve `.xml` filenames, XML declaration, newline format and BOM handling.
- Reapply open resource edits when rendering layouts that reference them.
- Extend draft selection paths to XML elements while retaining support for older layout draft paths.
- Update the editor entry point and README to version 0.2.9.6. Keep 0.2.9.5 available for comparison.

Validation: `python scripts/validate.py` and `node scripts/check-syntax.cjs` passed. Chrome integration checks passed for skin and source geometry, independent offsets, numeric resizing, duplicate/delete history, selection paths, change review, document switching, template widgets, font XML and saving through an in-memory native file handle. Native pointer dragging of the existing move and resize handles also updated the selected State XML correctly. Real OS save-picker interaction and in-game behavior were not tested.

Copy to your official repository: `site/Kenshi_UI_Layout_Editor_0.2.9.6.html`, `site/index.html`, `site/changelog.md`, and `README.md`. The HTML includes all new application code; dependency files are unchanged. The additional files in `scripts/` provide the reproducible upgrade source and browser integration checks.

Resource previews approximate MyGUI. Fonts and resources without widget geometry remain editable through the hierarchy and XML editor. Texture pixels are unchanged; this edits their XML definitions.
