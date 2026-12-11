# 📚 Step-by-step: Put your portfolio live on Vercel (free)

Vercel's **Hobby** plan is free for personal projects. Your portfolio will get a free web address
like `https://arianne-santos.vercel.app`, and every time you push changes to GitHub, Vercel
updates the live site automatically.

> **Why GitHub first?** Vercel reads your website from a GitHub repository. If you haven't
> set up Git and GitHub yet, do **Part A** of `1_GITHUB_GUIDE.md` first.

---

## Step 1 — Get the portfolio ready

1. Open the **Portfolio** folder in VS Code (**File → Open Folder…**).
2. Make sure your content is final (photos added, sample projects replaced — see `README.md`).
3. Build the site in the terminal:

```powershell
python build.py
```

> ⚠️ Vercel does **not** run Python for you. `build.py` creates `assets/js/site-data.js`,
> and *that* file is what goes online. **Always run `python build.py` before uploading.**

---

## Step 2 — Upload the portfolio to GitHub

Using VS Code (easiest):
1. Click the **Source Control** icon on the left sidebar.
2. Click **Publish to GitHub** → **Publish to GitHub public repository**.
3. Name it `portfolio` (or `digital-portfolio`).
4. When asked which files to include, keep everything selected → **OK**.

Or with the terminal (after creating an empty `portfolio` repository on github.com):

```powershell
git init
```
```powershell
git add .
```
```powershell
git commit -m "My digital portfolio"
```
```powershell
git branch -M main
```
```powershell
git remote add origin https://github.com/yourusername/portfolio.git
```
```powershell
git push -u origin main
```

---

## Step 3 — Create a free Vercel account

1. Go to <https://vercel.com/signup>.
2. Choose the **Hobby** plan (free, personal use).
3. Click **Continue with GitHub** and approve the connection. Using GitHub to sign in makes the next step one click.

---

## Step 4 — Import and deploy

1. On your Vercel dashboard, click **Add New… → Project**.
2. Under **Import Git Repository**, find `portfolio` and click **Import**.
   (If it's not listed, click **Adjust GitHub App Permissions** and allow Vercel to see the repository.)
3. On the **Configure Project** screen:
   - **Project Name:** something like `arianne-santos` — this becomes your web address.
   - **Framework Preset:** `Other`
   - **Root Directory:** `./` (leave as is)
   - **Build and Output Settings:** leave everything **empty / off**. It's a ready-made static site, so nothing needs building.
4. Click **Deploy**.
5. Wait about 30 seconds for the 🎉 confetti, then click **Continue to Dashboard → Visit**.

Your site is live at `https://<project-name>.vercel.app`. 📚

---

## Step 5 — Check the live site

Open every page and check:
- [ ] All six pages open from the menu.
- [ ] Photos and galleries load.
- [ ] **Resume → Print / Save as PDF** prints a clean one-column resume.
- [ ] **Download PDF** downloads your resume.
- [ ] GitHub, LinkedIn and email links work.
- [ ] No "SAMPLE" project cards show (sample cards and yellow helper notes only appear on your own computer, never on the live site).
- [ ] The site looks good on your phone too.

---

## Step 6 — Updating your portfolio later

Every time you change something:

1. Edit your files (or add photos).
2. Rebuild:

```powershell
python build.py
```

3. In VS Code **Source Control**: type a message (e.g. "Add capstone project") → **✓ Commit** → **Sync Changes**.

Vercel sees the new commit on GitHub and redeploys automatically within about a minute.

---

## Optional extras

- **Change your web address:** Vercel → your project → **Settings → Domains** → edit the `.vercel.app` name
  (it must be unique). You can also connect a domain you buy, like `ariannesantos.com`.
- **Share it:** put the link on your LinkedIn (**Contact info → Website**), your resume, and your email signature.
- **Not showing your changes?** Make sure you ran `python build.py` *before* committing, then refresh with **Ctrl + F5**.

---

## Before you share the link — privacy checklist

Your portfolio will be **public**. Please double-check:
- [ ] You're OK with your email and LinkedIn being shown.
- [ ] McCormick allows the internship photos you're posting, and no screenshot shows confidential sales numbers, prices or internal documents (blur them if needed).
- [ ] The accomplishment reports in `files/` include your supervisor's name and signature — ask your supervisor or adviser if you're unsure about posting them, or remove those links from `internship.html`.
- [ ] No classmates' personal information is in your project files.
