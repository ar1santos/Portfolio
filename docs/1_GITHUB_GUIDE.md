# 📚 Step-by-step: Upload your projects to GitHub and show them in your portfolio

This guide has three parts:

- **Part A** – one-time setup (Git + GitHub account)
- **Part B** – upload each academic project to GitHub
- **Part C** – connect those projects to your portfolio's *Exemplary Academic Work* page

---

## Part A — One-time setup (about 10 minutes)

### A1. Create a GitHub account
1. Go to <https://github.com> → **Sign up**.
2. Pick a professional username (e.g. `ariannesantos` or `arss-santos`) — it will appear in your project links.
3. Verify your email.

### A2. Install Git
1. Download Git for Windows: <https://git-scm.com/download/win>
2. Run the installer and keep clicking **Next** (the default options are fine).
3. **Restart Visual Studio Code** after installing.

### A3. Tell Git who you are
In VS Code, open the terminal (**Terminal → New Terminal**) and run these two lines
(use the same email as your GitHub account):

```powershell
git config --global user.name "Arianne Renae Santos"
```

```powershell
git config --global user.email "your-github-email@example.com"
```

### A4. Sign VS Code in to GitHub
1. Click the **Accounts** icon (the little person, bottom-left of VS Code).
2. Choose **Sign in with GitHub to use GitHub…** and approve it in your browser.

---

## Part B — Upload a project to GitHub

Do this once for **each** project you want to show (capstone, data visualization project, etc.).

> ⚠️ **Before uploading, remove anything private:** passwords, API keys, `.env` files,
> classmates' personal data, and any company/confidential data (for example McCormick sales files).
> Repositories are public by default.

### Option 1 — The easy way, inside VS Code (recommended)
1. **File → Open Folder…** and open your project's folder.
2. Add a `README.md` file in the project folder that explains it (see the template at the bottom of this guide).
3. Click the **Source Control** icon on the left sidebar (it looks like a branch: `⑂`).
4. Click **Publish to GitHub**.
5. Choose **Publish to GitHub public repository**.
6. Give it a clear name, e.g. `capstone-inventory-system` or `data-viz-sales-dashboard`.
7. VS Code asks which files to include — untick anything private → **OK**.
8. Click **Open on GitHub** when it finishes. 🎉 Copy the link (e.g. `https://github.com/yourusername/capstone-inventory-system`).

**Updating later:** after you change files, go to **Source Control**, type a short message
(e.g. "Add final report"), click **✓ Commit**, then **Sync Changes**.

### Option 2 — Using the terminal
1. On GitHub, click **+ → New repository**, type a name, keep it **Public**, and click **Create repository** (do *not* add a README there).
2. In VS Code, open your project folder and the terminal, then run these one at a time
   (replace `yourusername` and `your-repo-name`):

```powershell
git init
```
```powershell
git add .
```
```powershell
git commit -m "First upload"
```
```powershell
git branch -M main
```
```powershell
git remote add origin https://github.com/yourusername/your-repo-name.git
```
```powershell
git push -u origin main
```

### What if my project isn't code? (reports, case studies, slide decks, designs)
- **Easiest:** copy the PDF into your portfolio's `files/` folder and link it with `"file"` in Part C — no GitHub needed.
- **Or on GitHub:** create a new repository on github.com → **Add file → Upload files** → drag in your PDF/PPTX/images → **Commit changes**.

### Make each repository look professional
On the repository page on GitHub, click the ⚙️ next to **About** (right side) and:
- write a one-line **description**,
- add **topics** like `information-systems`, `data-science`, `csharp`, `sql`,
- if the project has a live website, put the link in **Website**.

---

## Part C — Connect your projects to the portfolio

There are two ways your projects appear on **academic.html**. Use both!

### C1. Featured project cards (you write these)
1. In VS Code, open `data/projects.json`.
2. Each `{ ... }` block is one card. Replace the SAMPLE text with your real project:

```json
{
  "title": "Inventory Management System (Capstone)",
  "type": "Group",
  "course": "ISPROJ2",
  "year": "2026",
  "description": "A web system that helps ... track ... so that ...",
  "role": "Project manager and database designer",
  "tags": ["C#", "SQL Server", "Project Management"],
  "github": "https://github.com/yourusername/capstone-inventory-system",
  "live": "",
  "file": "files/Capstone_Final_Paper.pdf",
  "image": "images/projects/capstone.png",
  "placeholder": false
}
```

   - `type` must be `"Individual"` or `"Group"` (the page has a filter for each).
   - `github` → the repository link from Part B (makes a **GitHub repo ↗** button).
   - `live` → a live website link, if any.
   - `file` → a PDF you put in the `files/` folder.
   - `image` → a screenshot you put in `images/projects/`.
   - Change `"placeholder": true` to `false` — sample cards are **hidden on the live site** until you do.
3. To add another project, copy a whole `{ ... }` block, paste it after a comma, and edit it.
4. Run the build (in the VS Code terminal):

```powershell
python build.py
```

### C2. Automatic "More repositories" list (pulled from GitHub)
1. Open `data/site.json` and type your GitHub username:

```json
"github_username": "yourusername",
```

2. Optional: hide repos you don't want shown with `"github_exclude_repos": ["old-test-repo"]`.
3. Run `python build.py` again. It downloads your public repositories (name, description,
   language, last update) and lists them under **More repositories**. A **GitHub** link also
   appears in the footer of every page.

> Run `python build.py` whenever you add a new repo, so the list stays up to date.

### C3. Check it
Run `python serve.py` (or press **F5** in VS Code and choose **📚 Preview portfolio**), open
**Academic Work**, and click your buttons to make sure every link works.

---

## README template for your project repositories

Create a file called `README.md` in each project folder and fill this in:

```markdown
# Project Title

One or two sentences on what this project does and who it's for.

## 👩‍💻 My role
Individual / Group project for COURSE CODE (Term, Year). I was responsible for ...

## 🛠️ Built with
- C# / SQL Server / HTML & CSS / Python / Excel ...

## ✨ Features
- Feature 1
- Feature 2

## 📸 Screenshots
![Main screen](screenshots/main.png)

## 📚 What I learned
A few sentences about the skills this project taught you.
```
