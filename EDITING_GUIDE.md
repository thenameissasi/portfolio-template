# 📖 Guide: Editing `portfolio.toml`

All website content for your portfolio is managed inside [`portfolio.toml`](./portfolio.toml). Open it in any text editor (such as VS Code, Sublime Text, Vim, or Notepad) and customize the sections described below.

---

## 🛠️ Configuration Sections

### 1. Profile Section (`[profile]`)
Defines your main personal details shown in the hero header.

```toml
[profile]
name = "John Doe"
avatar = "assets/avatar.jpg" # Local filepath or web image URL
bio = "Software Engineer & Hardware Enthusiast building high-performance systems and open-source tools."
```

---

### 2. Feature Toggles (`[features]`)
Control which optional sections or navigation items appear on your website (`true` to show, `false` to hide):

```toml
[features]
show_about = true
show_experience = true
show_projects = true
show_skills = true
show_blogs = true       # Set to false to hide the Blogs section
show_resume = true      # Set to false to hide the Resume PDF button
show_contact = true
```

---

### 3. Links & Socials (`[links]`)
Set up external links for your header icons and footer:

```toml
[links]
x = "https://x.com/username"
github = "https://github.com/username"
linkedin = "https://linkedin.com/in/username"
email = "john.doe@example.com"
website = "https://username.github.io"
resume = "assets/resume.pdf" # Local asset path OR remote URL (e.g. "https://domain.com/resume.pdf")
template = "https://github.com/thenameissasi/portfolio-template"
```

---

### 4. Experience Section (`[[experience]]`)
Add one or more experience blocks using `[[experience]]` entries:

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

---

### 5. Projects Section (`[[projects]]`)
Add your key projects using `[[projects]]` entries:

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

---

### 6. Writing / Blogs Section (`[[blogs]]`)
Add blog posts or technical articles using `[[blogs]]` entries:

```toml
[[blogs]]
title = "Building Fast Minimal Websites with Zero Framework Overhead"
date = "Jun 2026"
url = "https://yourblogdomain.com/post-slug" # Clicking title opens article
summary = "A deep dive into compiling simple TOML configuration files into pitch-black HTML/CSS."
```

---

### 7. Technical Skills Section (`[[skills]]`)
Group your skills into categories using `[[skills]]` entries:

```toml
[[skills]]
category = "Languages"
items = "C++, C, Rust, Python, SystemVerilog"

[[skills]]
category = "Tools & Infrastructure"
items = "Linux, Git, Docker, CMake, GDB, Valgrind"
```

---

## ⚡ Rebuilding After Edits

Once you save changes to `portfolio.toml`, compile the website by running:

```bash
python3 build.py
```

Or keep the watcher running in the background to automatically recompile on save:

```bash
python3 build.py --watch
```
