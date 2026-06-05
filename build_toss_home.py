# -*- coding: utf-8 -*-
from pathlib import Path

INDEX = r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c \u2014 \uc804\uad6d \ub2e8\uc704 IT Total \uc11c\ube44\uc2a4, \ud1b5\ud569\uc720\uc9c0\ubcf4\uc218 \ubc0f \uc2dc\uc2a4\ud15c \uad6c\ucd95 \uc804\ubb38\uae30\uc5c5" />
  <title>\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c | IT Total Service</title>
  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
  <link href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css" rel="stylesheet" />
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <header class="header" id="top">
    <div class="wrap header__inner">
      <a href="#top" class="logo" aria-label="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c \ud648">
        <img src="ci.png" alt="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c" width="168" height="48" />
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
    <section class="intro">
      <div class="wrap intro__inner reveal">
        <p class="intro__eyebrow">IT \uc11c\ube44\uc2a4 \uc804\ubb38\uae30\uc5c5</p>
        <h1 class="intro__title">
          \uae30\uc5c5 IT\ub97c \ud55c\uacf3\uc5d0,<br />
          \uac00\uce58 \ucc3d\uc870\uae4c\uc9c0
        </h1>
        <p class="intro__desc">
          \uc804\uad6d \ub2e8\uc704\uc758 \ud1b5\ud569\uc720\uc9c0\ubcf4\uc218 \ubc0f \uc2dc\uc2a4\ud15c \uad6c\ucd95 \uc11c\ube44\uc2a4 \ub4f1<br />
          <strong>IT Total \uc11c\ube44\uc2a4</strong>\ub85c \uace0\uac1d\uc758 \ube44\uc988\ub2c8\uc2a4\ub97c \ub3c4\uc640\ub4dc\ub9bd\ub2c8\ub2e4.
        </p>
        <div class="intro__actions">
          <a href="#services" class="btn btn--primary">\uc11c\ube44\uc2a4 \ubcf4\uae30</a>
          <a href="#contact" class="btn btn--secondary">\uc0c1\ub2f4 \ubb38\uc758</a>
        </div>
      </div>
      <div class="intro__visual wrap reveal" aria-hidden="true">
        <div class="device">
          <div class="device__bar">
            <span></span><span></span><span></span>
          </div>
          <div class="device__body">
            <div class="stat-card stat-card--main">
              <span class="stat-card__label">IT \uc6b4\uc601 \ud604\ud669</span>
              <strong class="stat-card__value">99.9%</strong>
              <span class="stat-card__sub">\uc548\uc815 \uc6b4\uc601 \uc911</span>
            </div>
            <div class="stat-card">
              <span class="stat-card__label">\ud1b5\ud569 \uc720\uc9c0\ubcf4\uc218</span>
              <strong class="stat-card__value">\uc804\uad6d</strong>
            </div>
            <div class="stat-card">
              <span class="stat-card__label">\uc2dc\uc2a4\ud15c \uad6c\ucd95</span>
              <strong class="stat-card__value">Total</strong>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="feature" id="services">
      <div class="wrap feature__inner reveal">
        <div class="feature__text">
          <p class="feature__tag"># \ud1b5\ud569 &#183; \uc720\uc9c0\ubcf4\uc218</p>
          <h2 class="feature__title">\uc804\uad6d \ub2e8\uc704 \uc720\uc9c0\ubcf4\uc218,<br />\ud55c\uacf3\uc5d0\uc11c \uad00\ub9ac\ud558\uc138\uc694</h2>
          <p class="feature__desc">
            \uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c\uc5d0 IT \uc778\ud504\ub77c\ub97c \uc5f0\uacb0\ud574 \ubcf4\uc138\uc694.
            \uc7a5\uc560 \ub300\uc751, \uc6b4\uc601 \ud6a8\uc728, \uc790\uc0b0 \uad00\ub9ac\uae4c\uc9c0 \uc804\uad6d \uc5b4\ub514\uc11c\ub098 \ud55c \ubc88\uc5d0 \ubcfc \uc218 \uc788\uc5b4\uc694.
          </p>
        </div>
        <div class="feature__panel">
          <div class="panel-card">
            <div class="panel-card__row">
              <span>\uc11c\ubc84 \uc7a5\uc560</span>
              <em class="badge badge--ok">\uc815\uc0c1</em>
            </div>
            <div class="panel-card__row">
              <span>\ub124\ud2b8\uc6cc\ud06c</span>
              <em class="badge badge--ok">\uc815\uc0c1</em>
            </div>
            <div class="panel-card__row">
              <span>\ubcf4\uc548 \uc810\uac80</span>
              <em class="badge badge--ok">\uc644\ub8cc</em>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="feature feature--reverse" id="build">
      <div class="wrap feature__inner reveal">
        <div class="feature__text">
          <p class="feature__tag"># \uc2dc\uc2a4\ud15c &#183; \uad6c\ucd95</p>
          <h2 class="feature__title">\uc694\uad6c\uc0ac\ud56d\uc5d0 \ub531 \ub9de\ub294<br />\uc548\uc815\uc801\uc778 IT \uae30\ubc18\uc744 \ub9cc\ub4e4\uc5b4 \ubcf4\uc138\uc694</h2>
          <p class="feature__desc">
            \uc124\uacc4&#183;\uad6c\ucd95&#183;\uc774\uad00\uae4c\uc9c0 \uc6d0\uc2a4\ud1b5\uc73c\ub85c \uc9c4\ud589\ud569\ub2c8\ub2e4.
            \uace0\uac1d Needs\ub97c \uba85\ud655\ud788 \ud30c\uc545\ud558\uace0 \ucd5c\uc0c1\uc758 IT \ud658\uacbd\uc744 \uc81c\uc548\ud569\ub2c8\ub2e4.
          </p>
        </div>
        <div class="feature__panel">
          <div class="panel-card panel-card--stack">
            <article>
              <h3>01 \uc124\uacc4</h3>
              <p>\uc694\uad6c\uc0ac\ud56d \ubd84\uc11d \ubc0f \uc544\ud0a4\ud14d\ucc98 \uc124\uacc4</p>
            </article>
            <article>
              <h3>02 \uad6c\ucd95</h3>
              <p>\uc548\uc815\uc801\uc778 \uc2dc\uc2a4\ud15c \uad6c\ucd95 \ubc0f \ud14c\uc2a4\ud2b8</p>
            </article>
            <article>
              <h3>03 \uc6b4\uc601</h3>
              <p>\uad6c\ucd95 \ud6c4 \uc9c0\uc18d \uc720\uc9c0\ubcf4\uc218 \uc5f0\uacc4</p>
            </article>
          </div>
        </div>
      </div>
    </section>

    <section class="feature" id="total">
      <div class="wrap feature__inner reveal">
        <div class="feature__text">
          <p class="feature__tag"># IT Total &#183; \uc11c\ube44\uc2a4</p>
          <h2 class="feature__title">IT \uc804 \uacfc\uc815\uc744<br />\ud1b5\ud569\uc73c\ub85c \uad00\ub9ac\ud558\uc138\uc694</h2>
          <p class="feature__desc">
            \uc720\uc9c0\ubcf4\uc218\ubd80\ud130 \uad6c\ucd95\uae4c\uc9c0, \uae30\uc5c5 IT \uc804 \uacfc\uc815\uc744 \uc6d0\uc2a4\ud1b5\uc73c\ub85c \uc9c0\uc6d0\ud569\ub2c8\ub2e4.
            \ubd80\ub2f4\uc740 \uc904\uc774\uace0 \uc0dd\uc0b0\uc131\uc740 \ub192\uc5ec \ub4dc\ub9bd\ub2c8\ub2e4.
          </p>
        </div>
        <div class="feature__panel">
          <div class="ring-card">
            <div class="ring-card__core">IT<br />Total</div>
            <span class="ring-card__item" style="--i:0">\uc720\uc9c0\ubcf4\uc218</span>
            <span class="ring-card__item" style="--i:1">\uad6c\ucd95</span>
            <span class="ring-card__item" style="--i:2">\uc790\uc0b0\uad00\ub9ac</span>
            <span class="ring-card__item" style="--i:3">\ucee8\uc124\ud305</span>
          </div>
        </div>
      </div>
    </section>

    <section class="statement reveal">
      <div class="wrap">
        <p class="statement__eyebrow">\uad81\uadf9\uc801\uc778 IT \ud30c\ud2b8\ub108</p>
        <h2 class="statement__title">IT\ub97c \ub118\uc5b4<br />\uac00\uce58 \ucc3d\uc870\ub85c</h2>
        <p class="statement__desc">
          \uc55e\uc73c\ub85c\ub3c4 \uace0\uac1d \uc5ec\ub7ec\ubd84\uc758 <strong>\uac00\uce58\ucc3d\uc870</strong>\uc5d0 \uc55e\uc7a5\uc11c\ub294 \uae30\uc5c5\uc774 \ub418\uaca0\uc2b5\ub2c8\ub2e4.
        </p>
      </div>
    </section>

    <section class="section-block" id="about">
      <div class="wrap reveal">
        <div class="section-block__head">
          <p class="feature__tag"># \ud68c\uc0ac \uc18c\uac1c</p>
          <h2 class="feature__title">\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c</h2>
        </div>
        <div class="about-card">
          <img src="ci.png" alt="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c CI" class="about-card__logo" width="240" height="68" />
          <p>
            \uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c\uc740 \uc804\uad6d \ub2e8\uc704\uc758 \ud1b5\ud569\uc720\uc9c0\ubcf4\uc218 \ubc0f \uc2dc\uc2a4\ud15c\uad6c\ucd95 \uc11c\ube44\uc2a4 \ub4f1
            <strong>IT Total \uc11c\ube44\uc2a4</strong> \uc81c\uacf5\uc744 \ud1b5\ud574 \uae30\uc5c5 IT \ud658\uacbd\uc744 \ud55c\uacf3\uc5d0\uc11c \uad00\ub9ac\ud560 \uc218 \uc788\ub3c4\ub85d \ub3d5\uc2b5\ub2c8\ub2e4.
          </p>
        </div>
      </div>
    </section>

    <section class="section-block section-block--grey" id="value">
      <div class="wrap reveal">
        <div class="section-block__head section-block__head--center">
          <p class="feature__tag"># \uac00\uce58 \ucc3d\ucd9c \ud504\ub85c\uc138\uc2a4</p>
          <h2 class="feature__title">\uace0\uac1d Needs \uc911\uc2ec\uc758 IT \ud658\uacbd \ucd5c\uc801\ud654</h2>
        </div>
        <div class="steps">
          <article class="step-card">
            <span class="step-card__num">1</span>
            <h3>Needs \ud30c\uc545</h3>
            <p>\uace0\uac1d Needs\uc758 \uba85\ud655\ud55c \ud30c\uc545</p>
          </article>
          <article class="step-card">
            <span class="step-card__num">2</span>
            <h3>IT \ud658\uacbd \ucd5c\uc801\ud654</h3>
            <p>\ucd5c\uc0c1\uc758 IT \ud658\uacbd \uad6c\ucd95</p>
          </article>
          <article class="step-card">
            <span class="step-card__num">3</span>
            <h3>\uc0dd\uc0b0\uc131 &#183; \ud6a8\uc728 \ud5a5\uc0c1</h3>
            <p>\uc5c5\ubb34\uc0dd\uc0b0\uc131 \ubc0f \ud6a8\uc728\uc131 \ud5a5\uc0c1</p>
          </article>
          <article class="step-card step-card--accent">
            <span class="step-card__num">&#10003;</span>
            <h3>IT \uc790\uc6d0 \uac00\uce58 \ud5a5\uc0c1</h3>
            <p>\uace0\uac1d\uc758 IT\uc790\uc6d0 \uac00\uce58\ud5a5\uc0c1</p>
          </article>
        </div>
      </div>
    </section>

    <section class="cta-banner" id="contact">
      <div class="wrap cta-banner__inner reveal">
        <h2>IT \ud30c\ud2b8\ub108\uac00 \ud544\uc694\ud558\uc2e0\uac00\uc694?</h2>
        <p>\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c\uacfc \ud568\uaed8 \ucd5c\uc801\uc758 IT \ud658\uacbd\uc744 \ub9cc\ub4e4\uc5b4 \ubcf4\uc138\uc694.</p>
        <a href="mailto:contact@atecsystem.co.kr" class="btn btn--primary btn--lg">\uc774\uba54\uc77c \ubb38\uc758</a>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap footer__inner">
      <img src="ci.png" alt="\uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c" class="footer__logo" width="140" height="40" />
      <p>&#169; <span id="year"></span> \uc5d0\uc774\ud14d\uc2dc\uc2a4\ud15c. All rights reserved.</p>
    </div>
  </footer>

  <script src="main.js"></script>
</body>
</html>
"""

def main():
    html = INDEX.encode("utf-8").decode("unicode_escape")
    path = Path(__file__).parent / "index.html"
    path.write_text(html, encoding="utf-8-sig", newline="\n")
    print("ok:", path)

if __name__ == "__main__":
    main()
