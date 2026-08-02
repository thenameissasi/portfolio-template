#!/usr/bin/env python3
"""
Portfolio Compiler / Generator
Compiles portfolio.toml into index.html matching Brian Lovin minimal aesthetic.
"""

import os
import sys
import time
import tomllib

def generate_html(data):
    profile = data.get("profile", {})
    links = data.get("links", {})
    features = data.get("features", {})
    experience = data.get("experience", [])
    projects = data.get("projects", [])
    skills = data.get("skills", [])
    blogs = data.get("blogs", [])

    show_about = features.get("show_about", True)
    show_experience = features.get("show_experience", True)
    show_projects = features.get("show_projects", True)
    show_skills = features.get("show_skills", True)
    show_blogs = features.get("show_blogs", True)
    show_resume = features.get("show_resume", True)
    show_contact = features.get("show_contact", True)

    name = profile.get("name", "John Doe")
    avatar = profile.get("avatar", "assets/avatar.jpg")
    bio = profile.get("bio", "")

    x_url = links.get("x", "https://x.com/username")
    github_url = links.get("github", "https://github.com/username")
    linkedin_url = links.get("linkedin", "https://linkedin.com/in/username")
    email_url = links.get("email", "john.doe@example.com")
    website_url = links.get("website", "https://username.github.io")
    resume_url = links.get("resume", "assets/resume.pdf")
    template_url = links.get("template", "https://github.com/thenameissasi/portfolio-template")

    # Dynamic Nav Links
    nav_about = '          <a href="#about" class="nav-item" onclick="document.getElementById(\'menu-toggle\').checked = false">About</a>\n' if show_about else ''
    nav_experience = '          <a href="#experience" class="nav-item" onclick="document.getElementById(\'menu-toggle\').checked = false">Experience</a>\n' if show_experience else ''
    nav_projects = '          <a href="#projects" class="nav-item" onclick="document.getElementById(\'menu-toggle\').checked = false">Projects</a>\n' if show_projects else ''
    nav_skills = '          <a href="#skills" class="nav-item" onclick="document.getElementById(\'menu-toggle\').checked = false">Skills</a>\n' if show_skills else ''
    nav_blogs = '          <a href="#blogs" class="nav-item" onclick="document.getElementById(\'menu-toggle\').checked = false">Blogs</a>\n' if show_blogs else ''
    nav_resume = f'          <a href="{resume_url}" target="_blank" rel="noopener noreferrer" class="nav-item nav-resume-btn">Resume PDF ↗</a>\n' if show_resume else ''

    # Hero Resume Action Button
    hero_resume_html = f"""
        <div class="hero-actions">
          <a href="{resume_url}" target="_blank" rel="noopener noreferrer" class="hero-resume-btn">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
              <polyline points="14 2 14 8 20 8"></polyline>
              <line x1="16" y1="13" x2="8" y2="13"></line>
              <line x1="16" y1="17" x2="8" y2="17"></line>
            </svg>
            Resume PDF ↗
          </a>
        </div>""" if show_resume else ""

    # Generate About / Hero Section
    about_html = f"""    <!-- Bio / Profile Hero Section -->
    <section id="about" class="hero-section">
      <div class="avatar-container">
        <img src="{avatar}" alt="{name}" class="avatar-img">
      </div>
      
      <h1 class="profile-name">{name}</h1>
      
      <p class="profile-bio">
        {bio}
      </p>

      <!-- Social Links Row -->
      <div class="social-links">
        <a href="{x_url}" target="_blank" rel="noopener noreferrer" aria-label="X Profile" class="social-icon-btn" title="X Profile">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
            <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
          </svg>
        </a>

        <a href="{github_url}" target="_blank" rel="noopener noreferrer" aria-label="GitHub Profile" class="social-icon-btn">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/>
          </svg>
        </a>

        <a href="{linkedin_url}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn Profile" class="social-icon-btn">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.46 10.9v8.37H9.25V10.9H6.46M7.86 6.75a1.46 1.46 0 1 0 0 2.92 1.46 1.46 0 0 0 0-2.92z"/>
          </svg>
        </a>

        <a href="mailto:{email_url}" aria-label="Email Me" class="social-icon-btn">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
            <polyline points="22,6 12,13 2,6"></polyline>
          </svg>
        </a>
      </div>{hero_resume_html}
    </section>\n\n""" if show_about else ""

    # Generate Blogs Section
    blogs_html = ""
    if show_blogs and blogs:
        blog_items = ""
        for b in blogs:
            b_url = b.get("url", "#")
            b_title = b.get("title", "")
            b_date = b.get("date", "")
            b_summary = b.get("summary", "")

            if b_url and b_url != "#":
                title_elem = f'<a href="{b_url}" target="_blank" rel="noopener noreferrer" class="blog-title-link">{b_title} <span class="external-arrow">↗</span></a>'
            else:
                title_elem = f'<span class="blog-title">{b_title}</span>'

            summary_p = f'\n          <p class="blog-summary">{b_summary}</p>' if b_summary else ''

            blog_items += f"""        <div class="blog-item">
          <div class="blog-header">
            {title_elem}
            <span class="blog-date">{b_date}</span>
          </div>{summary_p}
        </div>\n"""

        blogs_html = f"""    <!-- Blogs Section -->
    <section id="blogs" class="content-section">
      <h2 class="section-title">
        Blogs <span class="arrow">›</span>
      </h2>

      <div class="list-container">
{blog_items}      </div>
    </section>\n\n"""

    # Generate Experience Section
    exp_html = ""
    if show_experience and experience:
        item_blocks = ""
        for item in experience:
            bullets_html = "".join([f"              <li>{b}</li>\n" for b in item.get("bullets", [])])
            url = item.get("url")
            if url:
                title_html = f'<a href="{url}" target="_blank" rel="noopener noreferrer" class="item-title-link" onclick="event.stopPropagation();">{item.get("title", "")} <span class="external-arrow">↗</span></a>'
            else:
                title_html = f'<span class="item-title">{item.get("title", "")}</span>'

            item_blocks += f"""        <details class="item-details" open>
          <summary class="item-summary">
            <div class="item-header">
              {title_html}
              <span class="item-meta">{item.get('meta', '')}</span>
            </div>
            <span class="item-date">{item.get('date', '')}</span>
          </summary>
          <div class="item-content">
            <ul>
{bullets_html}            </ul>
          </div>
        </details>\n"""

        exp_html = f"""    <!-- Experience Section -->
    <section id="experience" class="content-section">
      <h2 class="section-title">
        Experience <span class="arrow">›</span>
      </h2>

      <div class="list-container">
{item_blocks}      </div>
    </section>\n\n"""

    # Generate Projects Section
    proj_html = ""
    if show_projects and projects:
        item_blocks = ""
        for idx, item in enumerate(projects, 1):
            bullets_html = "".join([f"              <li>{b}</li>\n" for b in item.get("bullets", [])])
            url = item.get("url")
            if url:
                title_html = f'<a href="{url}" target="_blank" rel="noopener noreferrer" class="item-title-link" onclick="event.stopPropagation();">{item.get("title", "")} <span class="external-arrow">↗</span></a>'
            else:
                title_html = f'<span class="item-title">{item.get("title", "")}</span>'

            item_blocks += f"""        <!-- Project {idx} -->
        <details class="item-details" open>
          <summary class="item-summary">
            <div class="item-header">
              {title_html}
              <span class="item-meta">{item.get('meta', '')}</span>
            </div>
            <span class="item-date">{item.get('date', '')}</span>
          </summary>
          <div class="item-content">
            <ul>
{bullets_html}            </ul>
          </div>
        </details>\n"""

        proj_html = f"""    <!-- Projects Section -->
    <section id="projects" class="content-section">
      <h2 class="section-title">
        Projects <span class="arrow">›</span>
      </h2>

      <div class="list-container">
{item_blocks}      </div>
    </section>\n\n"""

    # Generate Skills Section
    skills_html = ""
    if show_skills and skills:
        skill_cats = ""
        for sk in skills:
            cat = sk.get("category", "")
            vals = sk.get("items", "")
            label = "HDL" if cat.upper() == "HDL" else cat
            skill_cats += f"""        <div class="skill-category">
          <span class="skill-label">{label}</span>
          <span class="skill-val">{vals}</span>
        </div>\n"""

        skills_html = f"""    <!-- Technical Skills Section -->
    <section id="skills" class="content-section">
      <h2 class="section-title">
        Technical Skills <span class="arrow">›</span>
      </h2>

      <div class="skills-grid">
{skill_cats}      </div>
    </section>\n\n"""

    # Generate Footer / Contact Section
    if show_contact:
        footer_html = f"""    <!-- Contact & Footer -->
    <footer id="contact" class="site-footer">
      <h2 class="section-title">
        Connect <span class="arrow">›</span>
      </h2>
      <p class="footer-text">
        Feel free to reach out for research collaborations, hardware projects, or inquiries.
      </p>
      
      <div class="footer-contacts">
        <a href="mailto:{email_url}" class="footer-link">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
            <polyline points="22,6 12,13 2,6"></polyline>
          </svg>
          {email_url}
        </a>

        <a href="{x_url}" target="_blank" rel="noopener noreferrer" class="footer-link">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor">
            <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
          </svg>
          X (Twitter) Profile
        </a>

        <a href="{linkedin_url}" target="_blank" rel="noopener noreferrer" class="footer-link">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.46 10.9v8.37H9.25V10.9H6.46M7.86 6.75a1.46 1.46 0 1 0 0 2.92 1.46 1.46 0 0 0 0-2.92z"/>
          </svg>
          LinkedIn Profile
        </a>

        <a href="{github_url}" target="_blank" rel="noopener noreferrer" class="footer-link">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/>
          </svg>
          GitHub Profile
        </a>
      </div>

      <div class="footer-bottom">
        <p>© <a href="{website_url}" target="_blank" rel="noopener noreferrer" class="white-underline-link">{name}</a>. Inspired by <a href="https://brianlovin.com/" target="_blank" rel="noopener noreferrer" class="white-underline-link">Brian Lovin</a>. Built using <a href="{template_url}" target="_blank" rel="noopener noreferrer" class="white-underline-link">github.com/thenameissasi/portfolio-template</a>.</p>
      </div>
    </footer>"""
    else:
        footer_html = f"""    <!-- Minimal Footer -->
    <footer id="contact" class="site-footer">
      <div class="footer-bottom">
        <p>© <a href="{website_url}" target="_blank" rel="noopener noreferrer" class="white-underline-link">{name}</a>. Inspired by <a href="https://brianlovin.com/" target="_blank" rel="noopener noreferrer" class="white-underline-link">Brian Lovin</a>. Built using <a href="{template_url}" target="_blank" rel="noopener noreferrer" class="white-underline-link">github.com/thenameissasi/portfolio-template</a>.</p>
      </div>
    </footer>"""

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{name}</title>
  <meta name="description" content="Portfolio of {name}">
  
  <!-- Google Fonts: Inter -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  
  <link rel="stylesheet" href="styles.css">
</head>
<body>

  <!-- Navigation Bar -->
  <header class="site-header">
    <div class="header-inner">
      <input type="checkbox" id="menu-toggle" class="menu-toggle-checkbox">
      <label for="menu-toggle" class="menu-btn" aria-label="Toggle navigation menu">
        <svg class="icon-menu" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <line x1="3" y1="6" x2="21" y2="6"></line>
          <line x1="3" y1="12" x2="21" y2="12"></line>
          <line x1="3" y1="18" x2="21" y2="18"></line>
        </svg>
        <svg class="icon-close" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <line x1="18" y1="6" x2="6" y2="18"></line>
          <line x1="6" y1="6" x2="18" y2="18"></line>
        </svg>
      </label>

      <!-- Nav Menu Drawer / Overlay -->
      <nav class="nav-drawer">
        <label for="menu-toggle" class="nav-drawer-backdrop" aria-label="Close menu"></label>
        <div class="nav-links">
{nav_about}{nav_experience}{nav_projects}{nav_skills}{nav_blogs}{nav_resume}        </div>
      </nav>
    </div>
  </header>

  <!-- Main Content Container -->
  <main class="main-container">

{about_html}{exp_html}{proj_html}{skills_html}{blogs_html}{footer_html}
  </main>

</body>
</html>
"""
    return html_content

def build():
    config_file = "portfolio.toml"
    output_file = "index.html"

    if not os.path.exists(config_file):
        print(f"Error: {config_file} not found.")
        sys.exit(1)

    with open(config_file, "rb") as f:
        data = tomllib.load(f)

    html = generate_html(data)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f" Successfully compiled {config_file} -> {output_file}")

def watch():
    config_file = "portfolio.toml"
    print(f" Watching {config_file} for changes...")
    build()
    last_mtime = os.path.getmtime(config_file)
    try:
        while True:
            time.sleep(1)
            current_mtime = os.path.getmtime(config_file)
            if current_mtime != last_mtime:
                last_mtime = current_mtime
                print(f" File change detected. Recompiling...")
                build()
    except KeyboardInterrupt:
        print("\n Stopped watcher.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--watch":
        watch()
    else:
        build()
