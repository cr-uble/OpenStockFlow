# Publish from an iPhone

This is OpenStockFlow 0.3.0 with the same source files and an iPhone publication guide.

1. Save the ZIP in Files > On My iPhone or iCloud Drive > Downloads.
2. Tap it to extract, or long-press and choose Uncompress. Open the project folder containing README.md.
3. To publish without a desktop or paid Git client, create a new repository at https://github.com/new. Name it OpenStockFlow, choose Public when you are ready, and initialize with a README only.
4. In Safari on the repository page, choose Add file > Upload files. Select the intact OpenStockFlow-iPhone.zip from Files (not the extracted individual files). Commit it to the new repository.
5. Choose Code > Codespaces > Create codespace. Confirm that you have included usage remaining. Open the Terminal menu > New Terminal.
6. Paste this command, from the repository root:

```bash
tmp=$(mktemp -d) && unzip -q OpenStockFlow-iPhone.zip -d "$tmp" && cp -a "$tmp/OpenStockFlow/." . && git rm -- OpenStockFlow-iPhone.zip && git add -A && git status
```

Review the list of changes. The README, LICENSE, .github and openstockflow directories should now be at the repository root. The ZIP is removed from the final tree, but remains in commit history. This command is for a NEW repository, not one with existing work.

7. Commit and push:

```bash
git commit -m "Publish OpenStockFlow v0.3.0"
git push
```

If Git requests credentials, use GitHub's own authentication flow; never share tokens. If push fails, do not force-push; review the error.

8. Return to the repository on github.com and confirm the actual files are visible. View Actions to check CI. Enable public visibility only when ready. Copy the actual repository URL for your application. Do not claim adoption or contributions that do not exist.
9. Stop/delete the Codespace after confirming the push at https://github.com/codespaces. Personal accounts have an included usage quota; charges may apply beyond it. Deleting the Codespace after a successful push does not delete the repository.

Alternative: use Working Copy on iPhone to import the extracted project folder and push to GitHub. Pushing may require its paid Pro unlock.

No repository has been published by this archive. Project UI/browser and Docker runtime checks still await verification.
