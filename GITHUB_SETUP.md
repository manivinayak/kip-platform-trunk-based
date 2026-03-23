# GitHub Configuration Guide — Repo 1: Trunk-Based Development

This document walks through every GitHub setting step-by-step so Dan and Reagan can replicate this configuration.

## Step 1: Create the Repository

In GitHub organization (e.g., phData):
1. Click **New repository**.
2. Name: `kip-platform-trunk-based` (or similar).
3. Description: "Reference implementation of trunk-based development for KIP migration".
4. Public (so any KIP team can fork/learn).
5. Initialize with README (can overwrite).
6. Click **Create repository**.

## Step 2: Protect the `main` Branch

### Where to Start
1. Go to repository **Settings**.
2. left sidebar → **Branches**.
3. Under "Branch protection rules", click **Add rule**.

### Configure the Rule

**Branch name pattern:** `main`

### Settings to Enable

1. **Require a pull request before merging**
   - ✓ Enable
   - Require approvals: `1`
   - Dismiss stale PR approvals when new commits are pushed: ✓ Check
   - Require review from code owners: _Optional, check if you have CODEOWNERS file_

2. **Require status checks to pass before merging**
   - ✓ Enable
   - Require branches to be up to date before merging: ✓ Check
   - Status checks required:
     - `build` (will be created by workflow)
     - `test` (will be created by workflow)

3. **Require conversation resolution before merging**
   - ✓ Enable (optional but recommended)

4. **Require code reviews before merging**
   - Already covered above.

5. **Require deployments to succeed before merging**
   - ☐ Leave unchecked (you want dev to deploy after merge, not before).

6. **Require branches to be up to date before merging**
   - ✓ Already enabled above.

7. **Restrict who can push to matching branches**
   - ✓ Enable
   - Restrict pushes who can push to matching branches
   - Allow: _Select users/teams who can force push (typically only admins in emergencies)_

8. **Require linear history**
   - ☐ Unchecked (allows merge commits; if you prefer only squash/rebase, check this).

9. **Include administrators**
   - ✓ Recommend checking to enforce rules on admins too.

10. **Allow force pushes**
    - ☐ Leave unchecked.

11. **Allow deletions**
    - ☐ Leave unchecked.

### Save

Click **Create** to save the branch protection rule.

## Step 3: Create GitHub Environments

These environments control where and how code is deployed, and who can approve deployments.

### Environment 1: `dev`

1. Go to repository **Settings**.
2. Left sidebar → **Environments**.
3. Click **New environment**.
4. Name: `dev`
5. **Deploy branches and tags:** (default)
6. **Deployment branches:** Select "Protected branches" so only main can deploy to dev.
7. **Required reviewers:** _Leave empty_ (auto-deploy, no approval needed).
8. **Wait timer:** `0` (deploy immediately).
9. Click **Save environment**.

### Environment 2: `test`

1. Click **New environment**.
2. Name: `test`
3. **Deployment branches:** "Protected branches" (only main).
4. **Required reviewers:** 
   - ✓ Check "Require reviewers"
   - Add user(s) or team(s) who can approve test deployments (e.g., QA lead, platform team).
5. **Wait timer:** `0` (or adjust as needed).
6. Click **Save environment**.

### Environment 3: `prod`

1. Click **New environment**.
2. Name: `prod`
3. **Deployment branches:** "Protected branches" (only main).
4. **Required reviewers:**
   - ✓ Check "Require reviewers"
   - Add user(s) or team(s) who approve prod deployments (e.g., release manager, senior engineer).
5. **Wait timer:** `7200` (2 hours, optional safety window before prod deploy executes).
6. Click **Save environment**.

## Step 4: Configure Action Secrets (Optional)

If your workflows need secrets (Docker credentials, deployment keys, etc.):

1. Go to repository **Settings**.
2. Left sidebar → **Secrets and variables** → **Actions**.
3. Click **New repository secret**.
4. Add secrets used in workflows:
   - `DOCKER_USERNAME`, `DOCKER_PASSWORD` (if pushing Docker images).
   - `DEPLOY_KEY` (if SSH-ing to deployment server).
   - `API_TOKEN` (if calling external APIs).
5. Click **Add secret**.

Workflows reference these as `${{ secrets.SECRET_NAME }}`.

## Step 5: Add Workflow Files

Copy these to `.github/workflows/`:
- `test-on-pr.yml` — Runs tests on every PR to main.
- `deploy-dev.yml` — Auto-deploys to dev after merge to main.
- `deploy-test.yml` — Deploys to test with approval gate.
- `deploy-prod.yml` — Deploys to prod with approval gate (+ optional wait).

These files are included in this repository.

## Step 6: Verify the Workflow

1. Create a test branch: `git checkout -b test-trunk-flow main`
2. Make a dummy change (e.g., add a comment to `src/app.py`).
3. Commit and push: `git push origin test-trunk-flow`
4. Open a pull request on GitHub.
5. Watch Actions tab — tests should run automatically.
6. Get a team member to approve the PR.
7. Merge to `main`.
8. Watch Actions — dev deployment should trigger automatically.
9. Go to **Actions** → **deploy-dev** to see logs.
10. Once dev completes, test deployment will wait for approval (you can approve it manually).

## GitHub UI Reference

After configuration:
- **Branches** tab shows `main` is protected.
- **Environments** tab shows `dev`, `test`, `prod` with their approval settings.
- **Actions** tab shows workflow runs and their status.
- **Pull requests** enforce approval and status checks.

## What Dan and Reagan Should Know

- **Branch protection** is what prevents accidental direct pushes and enforces review.
- **Environments** are what enforce approvals per deployment target (dev is free, test needs sign-off, prod needs sign-off).
- **Workflows** are what actually run the tests and deployments.
- Together, they create a safe, auditable path from code to production.

## Troubleshooting

**Issue:** "Workflow file not found"
- **Solution:** Ensure `.github/workflows/` files are committed and pushed to `main` before opening PRs.

**Issue:** "Status check is pending"
- **Solution:** GitHub occasionally caches status check names. Click "Re-run" on the workflow to trigger it again.

**Issue:** "Required environment not found"
- **Solution:** Ensure environment name in workflow file matches exactly (case-sensitive) the environment name in Settings.

**Issue:** "Deployment waiting for review but I can't see the approval prompt"
- **Solution:** Go to **Actions** tab, click the workflow run, you'll see a button to review and approve.
