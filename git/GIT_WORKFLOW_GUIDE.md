# Git and GitHub Guide (Tasks 1 and 2)

Do these steps on your own computer. Replace `<username>` with your GitHub username (and use your own repo name).

## Task 1 - Setup

1. Install Git from https://git-scm.com/downloads and check: `git --version`
2. Create a GitHub account at https://github.com if you don't have one.
3. On GitHub: **New repository** > name `hr-attrition-analytics` > tick "Add a README" > Create.
4. One-time identity setup:

```bash
git config --global user.name "Ratnesh Kumar"
git config --global user.email "your-github-email@example.com"
```

5. Clone the repository:

```bash
git clone https://github.com/rat7050/hr-attrition-analytics.git
cd hr-attrition-analytics
```

6. Copy the contents of this project folder into the cloned folder (replace the README).
7. First commit and push:

```bash
git add .
git commit -m "Add project structure and raw dataset"
git push origin main
```

## Task 2 - Workflow with 3+ meaningful commits

Commit at natural milestones (take screenshots of `git log --oneline` and the GitHub commits page as proof):

```bash
git pull                                   # always pull first

git add data/raw data/cleaned scripts/analysis.py
git commit -m "Clean HR attrition dataset and add cleaned CSV"
git push

git add notebooks visualizations
git commit -m "Add EDA notebook and 11 visualizations"
git push

git add powerbi reports presentation
git commit -m "Add Power BI dashboard, project report and presentation"
git push

git add README.md
git commit -m "Add project documentation and business recommendations"
git push
```

Useful checks:

```bash
git status
git log --oneline
git diff
```

> Tip: Do the commits one by one on different days or sessions if you can; real, spaced-out commits look more genuine than all at once. Do not rewrite dates.

**GitHub Repository:** https://github.com/rat7050/hr-attrition-analytics