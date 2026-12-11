# Kenshi UI Layout Editor repository

- The application lives in `site/`; GitHub Pages deploys only this directory.
- Keep version numbers at the end of editor HTML filenames. Update the root redirect and guide when changing versions.
- Preserve original Kenshi dependency filenames and relative paths. Rebuild `bundled-resources.js` when dependency bytes change.
- Keep source and file-folder filters independent of loaded-document shortcuts.
- Preserve XML formatting, draft recovery, native save targets, and unsaved edits across switches.
- Run `python scripts/validate.py` and `node scripts/check-syntax.cjs` before committing hosting or asset changes.
- Do not publish, push, create a remote repository, or add a license without user authorization.
- Third-party textures, fonts and game files retain their own rights. Do not assign the editor's license to bundled dependencies.
- Follow the collection's README conventions when this repository is moved back into it. Main README: one title, concise Description, relevant sections, factual links, author footer. No invented remote URLs or reuse license.
