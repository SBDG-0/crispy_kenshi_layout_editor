# Changelog

- Move **Original layout overlay** and **Alignment guides and snapping** into a permanently visible group directly above **Element XML**, outside Comparison/reference and Dependency trace.
- Add **↶ View** reset controls to both canvases: choose **Fit** zoom and center the full canvas/texture. Atlas Fit accounts for both width and height.
- Shorten the jump controls to an icon plus **Selection** or **Region**, with descriptive tooltips and accessible labels.
- Restore the original inspector order: **Align / distribute selection**, **Comparison / reference**, **Dependency trace**, then the **Element XML** editor and actions. Keep the new view controls.
- Verified both View buttons in Chrome after zooming and jumping to a selection: each returns its zoom selector to Fit, centers the full canvas, and keeps it within the visible area. Static validation and JavaScript syntax checks also passed.

## 0.2.9.6 — 2026-12-14

- Add **Center selection** for the preview and **Center region** for the atlas, keeping the current zoom. Restore a hidden canvas when centering it.
- Match atlas move/resize handles to the regular canvas, including their icons, square size, outside placement, and shared **Small handles** checkbox. Add enough atlas padding to center regions near image edges.
- Add two side-by-side canvases: the existing element preview and the full texture atlas. Selecting a layout or template widget resolves its referenced skin and highlights the texture source regions.
- Add a draggable divider between the canvases. Drag to either edge to hide one canvas; double-click the divider to restore both. Arrow keys adjust the split, Home/End collapse, and Enter restores both. Remember the split between sessions.
- Match the canvas divider to the inspector divider: 7-pixel width, dark background, subtle borders, and accent highlight on hover, focus and drag.
- In the second canvas, select skin pieces and states, drag or resize source rectangles, or enter X/Y/W/H. Source changes update the owning skin XML, preserve template/layout geometry, and refresh previews. Open skin XML to review/save those changes; source undo/redo and recoverable drafts retain their owning document.
- Add independent atlas zoom, Alt + wheel / Alt + Ctrl + wheel zoom, and Alt + left-drag panning. Escape cancels a source drag. Texture pixels remain unchanged.
- Add a persistent **Small handles** checkbox beside **Show hidden**. It reduces move and resize handles to 10 × 10 screen pixels and places them outside the selection outline with a small gap. Uncheck it to restore the original handles. Applies to both layouts and XML resources.
- Make both move and resize handles square in general: default handles are 18 × 18 pixels, compact handles are 10 × 10 pixels, with square corners. Override the general button minimum height that previously stretched the handles.
- Place the move handle outside the left side, aligned with the outline's top edge, and the resize handle outside the right side, aligned with its bottom edge, matching the supplied green-box reference. Applies to both handle sizes.
- Add half a viewport of scrollable dotted padding on every side of the canvas (at least 80 pixels), so edge elements can be centered and outside handles remain accessible.
- Add Alt + left-drag canvas panning with a grabbing hand cursor. Panning takes priority over element movement, works over the canvas and its padding, and leaves XML unchanged. Alt + wheel zoom remains available.
- Add Alt + Ctrl + wheel fast zoom (25 percentage points per step). Alt + wheel keeps its existing 5-point speed; both preserve pointer anchoring and the existing zoom limits.
- Open and browse `.xml` documents alongside `.layout` files, including bundled `kenshi_skins.xml`, `kenshi_templates.xml` and `kenshi_fonts.xml`.
- Keep the existing interface, canvas, inspector, XML editor, file switching, draft recovery and save workflow.
- Browse resource elements in the existing hierarchy. Select a skin resource to preview its assembled pieces; select a BasisSkin to edit its assembled bounds. Select a State to edit its texture-source rectangle on the same canvas. Select a template to edit its widgets.
- Use the existing drag, resize, snapping, numeric geometry, keyboard nudge, multi-selection, undo and redo controls for resource rectangles. Source offsets and assembled offsets stay independent.
- Duplicate and delete XML elements with undo support. Review resource XML changes before saving and preserve `.xml` filenames, XML declaration, newline format and BOM handling.
- Reapply open resource edits when rendering layouts that reference them.
- Extend draft selection paths to XML elements while retaining support for older layout draft paths.
- Update the editor entry point and README to version 0.2.9.6. Keep 0.2.9.5 available for comparison.

Validation: `python scripts/validate.py` and `node scripts/check-syntax.cjs` passed. Chrome integration checks passed for skin and source geometry, independent offsets, numeric resizing, duplicate/delete history, selection paths, change review, document switching, template widgets, font XML and saving through an in-memory native file handle. Additional checks passed for automatically loading the owning skin from a template, source edits without changing template geometry or switching documents, source undo/redo, duplicate resource-name ownership, divider collapse/restore, and matching divider width/colors. Native pointer dragging verified source movement/resizing and divider collapse; double-click restored both canvases, and Ctrl+Z reversed a source drag. Real OS save-picker interaction and in-game behavior were not tested.

Copy the updated HTML as `Kenshi_UI_Layout_Editor.html` and copy `changelog.md` beside your existing dependencies. Keep the official repository's `Kenshi_UI_Layout_Editor.html` filename so its links and GitHub Actions continue to work. `README.md` contains updated usage instructions. The HTML includes all new application code; dependency files are unchanged. The additional files in `scripts/` provide the reproducible upgrade source and browser integration checks.

Resource previews approximate MyGUI. Fonts and resources without widget geometry remain editable through the hierarchy and XML editor. Texture pixels are unchanged; this edits their XML definitions.
