# Publish Kenshi UI Layout Editor on GitHub Pages

## 1. Put the repository in your collection

Extract the ZIP, including its hidden `.git` folder, then move the entire `_crispy_kenshi_ui_layout_editor_repo` folder to:

```text
E:\!programming\.crispy_github_repository\_crispy_kenshi_ui_layout_editor_repo
```

It is already initialized on `main` with an initial local commit. Do not copy it over an unrelated repository. Keep `site/dependencies/` intact.

The website's entry point is `site/index.html`, which opens the versioned editor beside it. Only `site/` is deployed, so these guides and Git metadata are not website artifacts.

## 2. Review included assets before publishing

Read [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The bundle contains Kenshi resources and third-party fonts. Confirm that you can redistribute them before pushing to a public repository or publishing Pages. No redistribution rights were verified by this setup.

## 3. Publish the local repository

### Option A — GitHub Desktop

1. Choose **File → Add local repository** and select the folder above.
2. Choose **Publish repository**, then choose your desired GitHub repository name and owner.
3. Use a public repository if using GitHub Free Pages. Other plans may support Pages from private repositories.
4. Publish after completing the asset review above.

### Option B — Git commands

1. On GitHub, create an empty repository. Do not initialize it with a README, license or `.gitignore`.
2. Copy its HTTPS clone URL from GitHub.
3. Open PowerShell in this local repository and run:

```powershell
git status
$repoUrl = Read-Host 'Paste the HTTPS clone URL of your new empty GitHub repository'
git remote add origin $repoUrl
git push -u origin main
```

Sign in to GitHub when prompted. If you already added `origin`, check `git remote -v` before changing anything. Do not force-push over existing repository history.

## 4. Enable Pages

1. Open your repository on GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment → Source**, select **GitHub Actions**. Do not choose branch deployment for this workflow.
4. Open **Actions → Deploy GitHub Pages → Run workflow**, select `main`, and run it. The first push may have attempted deployment before Pages was enabled; running it now handles that case.
5. Wait for the validation/build and deploy jobs to finish. Open the URL shown in the deployment or Settings → Pages.

The workflow uses GitHub's built-in token. You do not need a personal access token or repository secret. GitHub may ask you to allow Actions or approve the `github-pages` environment.

## 5. Try the online editor

Open the published URL in desktop Chrome or Edge. Bundled layouts should load automatically. Use **Add layout folder** or **Open file** to select your local mod files.

For custom dependencies, **Link dependencies** selects the local parent folder containing your `dependencies_*` alternatives. The hosted editor cannot scan your disk without your choice and permission. Your selected files are processed locally; the editor does not upload them to this repository.

The hosted site and a downloaded file are different browser origins. Settings and remembered permissions from the offline editor may not carry over. Reconnect folders when requested.

## 6. Update later

For an editor update:

1. Put the new versioned HTML in `site/`, beside `dependencies/`.
2. Update both the refresh destination and link in `site/index.html` to its exact filename, including case.
3. Update the version and editor link in `README.md`.
4. Keep dependency names unchanged. If changing dependency assets, run `python scripts/rebuild_bundle.py` to synchronize their embedded copy.
5. Run:

```powershell
python scripts/validate.py
node scripts/check-syntax.cjs
git add .
git commit -m "Update layout editor"
git push
```

A push to `main` validates and deploys the current `site/` automatically. Old editor filenames can remain for existing links, but visitors opening them will still run that older version. The root site opens the version selected in `site/index.html`.

## Troubleshooting

- **404 at the root:** confirm the workflow succeeded, Source is GitHub Actions, and `site/index.html` exists. Use the actual deployment URL shown by GitHub.
- **Missing skins/fonts:** keep `dependencies/` beside the HTML, preserve exact filename capitalization, and run the validation scripts.
- **Deployment permissions error:** enable Pages and Actions, check `github-pages` environment approvals and branch restrictions, then rerun the workflow.
- **Folder picker unavailable:** use desktop Chrome or Edge over the HTTPS Pages URL. Browser policy can disable file-system access.
- **Old UI after an update:** refresh the page, verify the root redirect selects the new file, and close an older version's tab.

## Official documentation

- [Configure the Pages publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [Use a custom Pages workflow](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

---

[Back to main page](README.md)

made with ❤️ by SavageBulldogOG
