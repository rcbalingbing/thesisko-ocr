# Contributing Guide

We use a **fork and pull request workflow**. Nobody pushes directly to `main` on the original repository. All changes arrive through reviewed pull requests.  

## 1. Fork and clone
1. Click **Fork** on the [original repository](https://github.com/thesisko-2026/thesisko-ocr)  
2. Clone **Your fork** (replace `username`):
```
    git clone https://github.com/username/thesisko-ocr.git
    cd thesisko-ocr
```
3. Add the original repository as `upstream`:
```
    git remote add upstream https://github.com/thesisko-2026/thesisko-ocr.git
    git remote -v
```
You should see two remotes:  
| Remote | Points to | Used for |
|----|----|----|
| `origin` | Your fork | Publishing your work |
| `upstream` | `thesisko-2026/thesisko-ocr` | Pulling the latest changes |
4. Set up the environment by following the [INSTALLATION](./INSTALLATION.md) steps.

## 2. Sync with the original before you start
```
    git checkout main
    git pull upstream main
    git push origin main
```

## 3. Create a branch for your work
Never work directly on `main`. Use a short, descriptive branch name:
```
    git checkout -b feature/feature-branch
```
Suggested prefixes: `feature/` for new functionality, `fix/` for bug fixes, `docs/` for documentation.

## 4. Make changes and commit
```
    git add .
    git commit -m "comming message"
```
Write a clear commit message that describe what changed and why. Keep each commit focused on one changed.

## 5. Push to your fork
```
    git push -u origin feature/feature-branch
```

## 6. Open a pull request
1. Go to your fork on Github and click **Compare & pull request**
2. Confirm the base repository is `thesiko-2026/thesisko-ocr` on branch `main`, and the head is your fork's branch
3. Describe what you changed and how to test it
4. Submit the pull request

## 7. Sync your fork after a merge
```
    git checkout main
    git pull upstream main
    git push origin main
    git branch -d feature/feature-branch
```

## Contributing guidelines
- Do not commit the `.venv/` folder, thesis manuscript, scans, or extracted text from real documents. Keep datasets out of the repository.
- If you add a new dependency, add it to `requirements.txt` in the same pull request.
- Test your changes locally before opening a pull request
- Keep pull requests small and focues so they are easy to review
