# ⚡ Minimal Developer Portfolio Generator

A pitch-black, pixel-perfect minimal portfolio site generator inspired by [brianlovin.com](https://brianlovin.com/).

Describe your entire portfolio (bio, experience, projects, skills, blogs) in a single human-readable configuration file ([`portfolio.toml`](./portfolio.toml)), and compile it to a static HTML/CSS website with a single command!

---

## ✨ Key Features

- 🎯 **Single Source of Truth**: Edit your content in [`portfolio.toml`](./portfolio.toml) — no manual HTML editing required.
- 🐍 **Zero External Dependencies**: Powered by Python 3 (`tomllib` built-in). No `npm`, `pip`, `node_modules`, or heavy frameworks.
- 🎛️ **Feature Toggles**: Easily turn sections on or off (`show_blogs = true/false`, `show_resume = true/false`).
- 🎨 **Modern Dark Aesthetic**: Pitch-black background (`#000000`), frosted glass header (`backdrop-filter: blur`), and deep background page blur on menu open.
- 📱 **Mobile Responsive**: Pure CSS drawer navigation menu with click-outside backdrop overlay.
- ⚡ **Instant Live Watcher**: Includes `--watch` mode to auto-recompile live whenever you save `portfolio.toml`.
- 🤖 **Automated GitHub Actions**: Built-in workflow compiles and deploys to GitHub Pages automatically on every `git push`.

---

## 📖 How to Edit `portfolio.toml`

All website content is managed inside [`portfolio.toml`](./portfolio.toml). For a detailed walkthrough on customizing each configuration section, see the dedicated [**Editing TOML Guide**](./EDITING_GUIDE.md).

---

## 🛠️ Local Development & Build Commands

### Compile Website (Once)
```bash
python3 build.py
```
*Output*: Generates/updates [`index.html`](./index.html).

### Live Watcher Mode
Keep `build.py` running in your terminal while editing `portfolio.toml`. It automatically re-compiles the moment you save:
```bash
python3 build.py --watch
```

### Preview Locally in Browser
Start a local development server:
```bash
python3 -m http.server 8080
```
Open `http://localhost:8080/` in your web browser.

---

## 🌐 How to Deploy to GitHub Pages

### Method 1: Automated GitHub Actions (Recommended)

1. Click the **Fork** button at the top right of this GitHub page.
2. Rename your forked repository to `<your-username>.github.io` in **Settings** → **General**.
3. In your fork, go to the **Actions** tab and click **"I understand my workflows, go ahead and enable them"**.
4. Go to **Settings** → **Pages** → under **Source**, select **GitHub Actions**.
5. Edit `portfolio.toml` and push your changes, or manually trigger the build from the **Actions** tab by selecting **Deploy Portfolio to GitHub Pages** and clicking **Run workflow**.
6. GitHub Actions will build and deploy your site to `https://<your-username>.github.io`! 🎉



### Method 2: Local Build & Manual Git Push (Static Branch Deployment)

If you prefer building locally and pushing the generated `index.html` directly:

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/<your-username>.github.io.git
   cd <your-username>.github.io
   ```
2. Edit `portfolio.toml` and compile:
   ```bash
   python3 build.py
   ```
3. Commit and push both `portfolio.toml` and `index.html`:
   ```bash
   git add .
   git commit -m "Updated portfolio content"
   git push origin main
   ```
4. Go to **Settings** → **Pages** in your GitHub repo.
5. Under **Source**, select **Deploy from a branch** → Branch `main` → Folder `/ (root)` → Click **Save**.

---

## 📁 File Structure

```text
portfolio-template/
├── portfolio.toml         # ✏️ Main content source file (Edit this!)
├── EDITING_GUIDE.md       # 📖 Complete guide for editing portfolio.toml
├── build.py               # ⚙️ Python compiler script
├── styles.css             # 🎨 CSS design system & blur animations
├── index.html             # 🌐 Compiled static HTML website
├── assets/
│   ├── avatar.jpg         # 👤 Profile photo
│   └── resume.pdf         # 📄 Resume PDF file
├── .github/
│   └── workflows/
│       └── deploy.yml     # 🤖 Automated GitHub Actions deployment workflow
└── README.md              # 📖 Full documentation guide
```

---

## 💡 Pro Tips

- **Relative vs External Resume Links**: You can point `resume` to a local file in `assets/resume.pdf` or directly to an external link like `https://domain.com/my-resume.pdf`.
- **Project Repository Links**: Adding `url = "https://github.com/user/repo"` to a project item makes the project heading clickable with an external arrow `↗`.
- **Custom Domain**: To use a custom domain (e.g. `yourname.com`), add a `CNAME` file in the project root containing your domain name.

---

## 📜 License & Credits

Inspired by [brianlovin.com](https://brianlovin.com/). Free and open-source under the MIT License.
