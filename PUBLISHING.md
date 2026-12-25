# Publish to GitHub

This source archive has not been uploaded to GitHub. You must create your own public repository and review the source before publication.

1. Sign into GitHub and choose **New repository**.
2. Enter `OpenStockFlow` as the repository name (or choose a different name if necessary).
3. Set visibility to Public if you're creating an open-source repository; review the files for sensitive information.
4. Do not initialize the repository with a separate README, license or gitignore; these are included in the archive.
5. From the extracted OpenStockFlow folder, run:

   ```sh
   git init
   git add .
   git commit -m "Publish OpenStockFlow 0.3.0 release candidate"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/OpenStockFlow.git
   git push -u origin main
   ```

   Replace YOUR-USERNAME with your actual GitHub username and use GitHub's supported authentication process. If Git asks you to configure identity, set your own name and email (or GitHub's noreply email).

6. Verify the public repository opens and GitHub recognizes the MIT license. Let the CI workflow run and verify its results.
7. Create a release tagged `v0.3.0` only after reviewing the source and confirming the tests are successful.

Optional description: **Local-first inventory and profitability tracking for independent retailers and resellers.**

Suggested topics: `inventory-management`, `small-business`, `sqlite`, `python`, `fifo`, `profitability`.

## Applying for an open-source sponsorship program

After actual publication, use your genuine public repository URL. Describe the functional MVP and planned improvements accurately. This archive does not establish real-world adoption, third-party contributions, dependency counts, or sponsorship eligibility. Verify your own role and the program's current criteria; do not claim simulated activity as real impact.
