# ⚡ Minimalist Developer Portfolio Generator

A pitch-black, pixel-perfect minimalist portfolio site generator inspired by [brianlovin.com](https://brianlovin.com/).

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

## 📖 Complete Guide: How to Edit `portfolio.toml`

All website content is managed inside [`portfolio.toml`](./portfolio.toml). Open it in any text editor (VS Code, Sublime, Vim, Notepad) and customize the fields below:

### 1. Profile Section (`[profile]`)
```toml
[profile]
name = "John Doe"
avatar = "assets/avatar.jpg" # Local filepath or web image URL
bio = "Software Engineer & Hardware Enthusiast building high-performance systems and open-source tools."
```

### 2. Feature Toggles (`[features]`)
Control which optional sections or buttons appear on your website:
```toml
[features]
show_blogs = true     # Set to false to hide the Blogs section
show_resume = true    # Set to false to hide the Resume PDF button
```

### 3. Links & Socials (`[links]`)
```toml
[links]
x = "https://x.com/username"
github = "https://github.com/username"
linkedin = "https://linkedin.com/in/username"
email = "john.doe@example.com"
website = "https://username.github.io"
resume = "assets/resume.pdf" # Local asset path OR remote URL (e.g. "https://domain.com/resume.pdf")
template = "https://github.com/thenameisasi/portfolio-template"
```

### 4. Experience Section (`[[experience]]`)
Add one or more experience blocks using `[[experience]]`:
```toml
[[experience]]
title = "Senior Systems Engineer"
meta = "Apex Tech Labs"
date = "2024 – Present"
url = "https://example.com" # Optional external link
bullets = [
  "Architected high-throughput data processing pipelines handling 100k+ events/sec.",
  "Designed custom SIMD acceleration modules in Rust and C++."
]
```

### 5. Projects Section (`[[projects]]`)
Add your key projects using `[[projects]]`:
```toml
[[projects]]
title = "HyperDrive: High-Performance Cache Engine"
meta = "Open Source Project"
date = "2026"
url = "https://github.com/username/hyperdrive" # Clicking title opens this repository
bullets = [
  "Built an in-memory key-value cache engine in C++ featuring non-blocking concurrency.",
  "Achieved 2.5x throughput improvement compared to redis benchmarks."
]
```

### 6. Writing / Blogs Section (`[[blogs]]`)
Add blog posts or technical articles using `[[blogs]]`:
```toml
[[blogs]]
title = "Building Fast Minimalist Websites with Zero Framework Overhead"
date = "Jun 2026"
url = "https://yourblogdomain.com/post-slug" # Clicking title opens article
summary = "A deep dive into compiling simple TOML configuration files into pitch-black HTML/CSS."
```

### 7. Technical Skills Section (`[[skills]]`)
Group your skills into categories using `[[skills]]`:
```toml
[[skills]]
category = "Languages"
items = "C++, C, Rust, Python, SystemVerilog"

[[skills]]
category = "Tools & Infrastructure"
items = "Linux, Git, Docker, CMake, GDB, Valgrind"
```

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

#### Option A: Forking this Repository
1. Click the **Fork** button at the top right of this GitHub page.
2. Rename your forked repository to `<your-username>.github.io` in **Settings** → **General**.
3. In your fork, go to the **Actions** tab and click **"I understand my workflows, go ahead and enable them"**.
4. Go to **Settings** → **Pages** → under **Source**, select **GitHub Actions**.
5. Clone your fork locally, edit `portfolio.toml`, and push:
   ```bash
   git clone https://github.com/<your-username>/<your-username>.github.io.git
   cd <your-username>.github.io
   # Edit portfolio.toml
   git add .
   git commit -m "Update portfolio content"
   git push origin main
   ```
6. GitHub Actions will automatically build and deploy your site to `https://<your-username>.github.io`! 🎉

---

#### Option B: Creating a New Repository from Scratch
1. Create a new repository on GitHub named `<your-username>.github.io`.
2. Clone or download this project folder onto your computer.
3. Edit [`portfolio.toml`](./portfolio.toml) with your info.
4. Push the project to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial portfolio release"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-username>.github.io.git
   git push -u origin main
   ```
5. On GitHub, go to **Settings** → **Pages** → **Source**, and select **GitHub Actions**.
6. Every `git push` will now automatically build and publish your site!

---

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
