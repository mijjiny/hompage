# -*- coding: utf-8 -*-
from pathlib import Path

INDEX = r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c \u2014 \uc804\uad6d \ub2e8\uc704 IT Total \uc11c\ube44\uc2a4, \ud1b5\ud569\uc720\uc9c0\ubcf4\uc218 \ubc0f \uc2dc\uc2a4\ud15c \uad6c\ucd95 \uc804\ubb38\uae30\uc5c5" />
  <title>\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c | IT Total Service</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700&amp;display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <header class="header" id="top">
    <div class="container header__inner">
      <a href="#top" class="logo" aria-label="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c \ud648">
        <img src="ci.png" alt="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c CI" width="200" height="56" />
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-menu" aria-label="\uba54\ub274 \uc5f4\uae30">
        <span></span><span></span><span></span>
      </button>
      <nav class="nav" id="nav-menu">
        <a href="#about">\ud68c\uc0ac\uc18c\uac1c</a>
        <a href="#services">\uc11c\ube44\uc2a4</a>
        <a href="#value">\uac00\uce58</a>
        <a href="#contact" class="nav__cta">\ubb38\uc758\ud558\uae30</a>
      </nav>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="hero__bg" aria-hidden="true"></div>
      <div class="container hero__content">
        <p class="hero__badge">IT \uc11c\ube44\uc2a4 \uc804\ubb38\uae30\uc5c5</p>
        <h1 class="hero__title">
          \uace0\uac1d\uc758 <span class="text-gradient">\uac00\uce58 \ucc3d\uc870</span>\uc5d0<br />
          \uc55e\uc7a5\uc11c\ub294 IT \ud30c\ud2b8\ub108
        </h1>
        <p class="hero__desc">
          \uc804\uad6d \ub2e8\uc704\uc758 \ud1b5\ud569\uc720\uc9c0\ubcf4\uc218 \ubc0f \uc2dc\uc2a4\ud15c \uad6c\ucd95 \uc11c\ube44\uc2a4 \ub4f1<br />
          <strong>IT Total \uc11c\ube44\uc2a4</strong>\ub97c \uc81c\uacf5\ud569\ub2c8\ub2e4.
        </p>
        <div class="hero__actions">
          <a href="#services" class="btn btn--primary">\uc11c\ube44\uc2a4 \ubcf4\uae30</a>
          <a href="#contact" class="btn btn--ghost">\uc0c1\ub2f4 \ubb38\uc758</a>
        </div>
      </div>
      <div class="hero__visual container" aria-hidden="true">
        <div class="hero-card hero-card--1">
          <span class="hero-card__icon" aria-hidden="true">&#128736;</span>
          <span>\ud1b5\ud569 \uc720\uc9c0\ubcf4\uc218</span>
        </div>
        <div class="hero-card hero-card--2">
          <span class="hero-card__icon" aria-hidden="true">&#9881;&#65039;</span>
          <span>\uc2dc\uc2a4\ud15c \uad6c\ucd95</span>
        </div>
        <div class="hero-card hero-card--3">
          <span class="hero-card__icon" aria-hidden="true">&#127760;</span>
          <span>\uc804\uad6d IT \uc11c\ube44\uc2a4</span>
        </div>
      </div>
    </section>

    <section class="section" id="about">
      <div class="container">
        <div class="section-head">
          <span class="section-label">About</span>
          <h2>\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c</h2>
        </div>
        <div class="about-grid">
          <div class="about-brand">
            <img src="ci.png" alt="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c CI \ub85c\uace0" class="about-logo" width="280" height="78" />
            <p class="about-lead">
              \uc55e\uc73c\ub85c\ub3c4 \uace0\uac1d \uc5ec\ub7ec\ubd84\uc758 <strong>\uac00\uce58\ucc3d\uc870</strong>\uc5d0 \uc55e\uc7a5\uc11c\ub294 \uae30\uc5c5\uc774 \ub418\uaca0\uc2b5\ub2c8\ub2e4.
            </p>
          </div>
          <div class="about-text">
            <p>
              \uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c\uc740 \uc804\uad6d \ub2e8\uc704\uc758 \ud1b5\ud569\uc720\uc9c0\ubcf4\uc218 \ubc0f \uc2dc\uc2a4\ud15c\uad6c\ucd95 \uc11c\ube44\uc2a4 \ub4f1
              <strong>IT Total \uc11c\ube44\uc2a4</strong> \uc81c\uacf5\uc744 \ud1b5\ud574 \uae30\uc5c5 IT \ud658\uacbd\uc744 \ud55c\uacf3\uc5d0\uc11c \uad00\ub9ac\ud560 \uc218 \uc788\ub3c4\ub85d \ub3d5\uc2b5\ub2c8\ub2e4.
            </p>
            <p>
              IT \uc11c\ube44\uc2a4 \uc804\ubb38\uae30\uc5c5\uc73c\ub85c\uc11c, \uace0\uac1d\uc758 \ube44\uc988\ub2c8\uc2a4 \ubaa9\ud45c\uc5d0 \ub9de\ucd98 \uc548\uc815\uc801\uc774\uace0 \ud6a8\uc728\uc801\uc778
              IT \uc778\ud504\ub77c\ub97c \uc124\uacc4&#183;\uc6b4\uc601\ud569\ub2c8\ub2e4.
            </p>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--alt" id="services">
      <div class="container">
        <div class="section-head section-head--center">
          <span class="section-label">Services</span>
          <h2>IT Total Service</h2>
          <p>\uc804\uad6d \uc5b4\ub514\uc11c\ub098 \uc5f0\uacb0\ub418\ub294 \ud1b5\ud569 IT \uc11c\ube44\uc2a4</p>
        </div>
        <div class="cards">
          <article class="card">
            <div class="card__icon" aria-hidden="true">01</div>
            <h3>\ud1b5\ud569 \uc720\uc9c0\ubcf4\uc218</h3>
            <p>\uc804\uad6d \ub2e8\uc704\uc758 \ud1b5\ud569 \uc720\uc9c0\ubcf4\uc218\ub85c \uc7a5\uc560 \ub300\uc751\uacfc \uc6b4\uc601 \ud6a8\uc728\uc744 \ub192\uc785\ub2c8\ub2e4.</p>
          </article>
          <article class="card">
            <div class="card__icon" aria-hidden="true">02</div>
            <h3>\uc2dc\uc2a4\ud15c \uad6c\ucd95</h3>
            <p>\uc694\uad6c\uc0ac\ud56d\uc5d0 \ub9de\ub294 \uc2dc\uc2a4\ud15c \uc124\uacc4&#183;\uad6c\ucd95\uc73c\ub85c \uc548\uc815\uc801\uc778 IT \uae30\ubc18\uc744 \ub9c8\ub828\ud569\ub2c8\ub2e4.</p>
          </article>
          <article class="card">
            <div class="card__icon" aria-hidden="true">03</div>
            <h3>IT Total \uc11c\ube44\uc2a4</h3>
            <p>\uc720\uc9c0\ubcf4\uc218\ubd80\ud130 \uad6c\ucd95\uae4c\uc9c0, \uae30\uc5c5 IT \uc804 \uacfc\uc815\uc744 \uc6d0\uc2a4\ud1b5\uc73c\ub85c \uc9c0\uc6d0\ud569\ub2c8\ub2e4.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section" id="value">
      <div class="container">
        <div class="value-layout">
          <div class="section-head">
            <span class="section-label">Value</span>
            <h2>\uace0\uac1d Needs \uc911\uc2ec\uc758<br />IT \ud658\uacbd \ucd5c\uc801\ud654</h2>
          </div>
          <div class="value-flow">
            <div class="value-step">
              <span class="value-step__num">1</span>
              <h3>Needs \ud30c\uc545</h3>
              <p>\uace0\uac1d Needs\uc758 \uba85\ud655\ud55c \ud30c\uc545</p>
            </div>
            <div class="value-arrow" aria-hidden="true">&#8594;</div>
            <div class="value-step">
              <span class="value-step__num">2</span>
              <h3>IT \ud658\uacbd \ucd5c\uc801\ud654</h3>
              <p>\ucd5c\uc0c1\uc758 IT \ud658\uacbd \uad6c\ucd95</p>
            </div>
            <div class="value-arrow" aria-hidden="true">&#8594;</div>
            <div class="value-step">
              <span class="value-step__num">3</span>
              <h3>\uc0dd\uc0b0\uc131 &#183; \ud6a8\uc728 \ud5a5\uc0c1</h3>
              <p>\uc5c5\ubb34\uc0dd\uc0b0\uc131 \ubc0f \ud6a8\uc728\uc131 \ud5a5\uc0c1</p>
            </div>
            <div class="value-arrow" aria-hidden="true">&#8594;</div>
            <div class="value-step value-step--highlight">
              <span class="value-step__num">&#10003;</span>
              <h3>IT \uc790\uc6d0 \uac00\uce58 \ud5a5\uc0c1</h3>
              <p>\uace0\uac1d\uc758 IT\uc790\uc6d0 \uac00\uce58\ud5a5\uc0c1</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="cta" id="contact">
      <div class="container cta__inner">
        <div class="cta__brand">
          <img src="ci.png" alt="" width="220" height="62" aria-hidden="true" />
        </div>
        <div>
          <h2>IT \ud30c\ud2b8\ub108\uac00 \ud544\uc694\ud558\uc2e0\uac00\uc694?</h2>
          <p>\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c\uacfc \ud568\uaed8 \ucd5c\uc801\uc758 IT \ud658\uacbd\uc744 \ub9cc\ub4e4\uc5b4 \ubcf4\uc138\uc694.</p>
          <a href="mailto:contact@atecsystem.co.kr" class="btn btn--primary btn--light">\uc774\uba54\uc77c \ubb38\uc758</a>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="container footer__inner">
      <img src="ci.png" alt="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c" class="footer__logo" width="160" height="44" />
      <p>&#169; <span id="year"></span> \uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c. All rights reserved.</p>
    </div>
  </footer>

  <script src="main.js"></script>
</body>
</html>
"""

MAIN_JS = r"""const header = document.querySelector(".header");
const navToggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".nav");
const yearEl = document.getElementById("year");

if (yearEl) {
  yearEl.textContent = String(new Date().getFullYear());
}

window.addEventListener("scroll", () => {
  header?.classList.toggle("is-scrolled", window.scrollY > 8);
});

navToggle?.addEventListener("click", () => {
  const open = navToggle.getAttribute("aria-expanded") === "true";
  navToggle.setAttribute("aria-expanded", String(!open));
  navToggle.setAttribute("aria-label", open ? "\uba54\ub274 \uc5f4\uae30" : "\uba54\ub274 \ub2eb\uae30");
  nav?.classList.toggle("is-open", !open);
});

nav?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    navToggle?.setAttribute("aria-expanded", "false");
    navToggle?.setAttribute("aria-label", "\uba54\ub274 \uc5f4\uae30");
    nav?.classList.remove("is-open");
  });
});
"""

def main():
    base = Path(__file__).parent
    index = INDEX.encode("utf-8").decode("unicode_escape")
    js = MAIN_JS.encode("utf-8").decode("unicode_escape")
    (base / "index.html").write_text(index, encoding="utf-8-sig", newline="\n")
    (base / "main.js").write_text(js, encoding="utf-8-sig", newline="\n")
    assert "\uc5d0\uc774\ud14d" in index
    print("written:", base / "index.html")

if __name__ == "__main__":
    main()
