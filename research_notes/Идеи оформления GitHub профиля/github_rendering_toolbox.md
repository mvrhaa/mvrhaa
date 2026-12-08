# GitHub profile README rendering toolbox: capabilities and hard limits (as of Dec 2026)

How the evidence was gathered: most findings below come from tests run on 2026-12-08, not only from docs or blog posts.

- **[GH-API] tests.** Test markup was rendered through GitHub's own Markdown REST endpoint (`POST /markdown`, `mode: gfm`, [docs](https://docs.github.com/en/rest/markdown/markdown)). This is the same pipeline that github.com uses: the output contains the same `<themed-picture>`, camo rewriting and `user-content-` id prefixes. Its output can still differ in small ways from the live profile page, for example relative-path resolution.
- **[CHROME] tests.** Small test SVGs were loaded through `<img>` in headless Google Chrome 156.0.8078.80 on macOS, and pixel colours were read back. Some runs used a local server that sent the exact `Content-Security-Policy` headers that camo and raw.githubusercontent.com send.
- **[LIVE] tests.** Response headers were read with `curl -I` from camo, raw.githubusercontent.com and GitHub Pages. Layout was measured with JavaScript on a live public github.com user profile page in a Chromium pane.

These tests have no public URL. They are labelled with their tag and date instead of a link.

---

## 1. Which HTML tags and attributes survive GitHub's sanitizer, and what gets stripped

### Takeaway
A README can only use structural HTML: `div`/`p`/`h*` with `align`, `picture`/`source` with any `media` query, `details`/`summary`, tables, `kbd`/`sub`/`sup`, and similar. Every styling and behaviour channel is removed: `style`, `class`, `<style>`, scripts, iframes, inline `<svg>`, image maps, form controls and `target`. All visual design therefore has to happen inside image files.

### Cited Findings
- **Survives with attributes, [GH-API 2026-12-08]:**
  - `<div align>`, `<p align>`, `<h1 align>`.
  - `<picture>` and `<source media srcset type width>`. Any media query is kept, for example `(prefers-color-scheme: dark)` and `(max-width: 700px)`.
  - `<img src width height alt title align hspace usemap>`.
  - `<a href title name>`.
  - `<details open>` and `<summary>`.
  - `kbd sub sup ins del s strike mark q samp var tt b i em strong ruby rt dl dt dd hr`. `<br clear="all">` also survives.
  - `<ol start type>` and `<li value>`, `<blockquote cite>`, `<pre lang>` (syntax-highlighted).
  - `<table width>`, and `<td valign colspan align width height nowrap>`.
  - `p` attributes `dir`, `lang`, `itemprop` and `tabindex`.
  - Raw API output: `<details open=""><summary>…<kbd>Ctrl</kbd> <sub>s</sub><sup>p</sup> <ins>i</ins> <del>d</del> <mark>m</mark>`
- **Stripped, inner text kept, [GH-API 2026-12-08]:**
  - Text-level tags: `u`, `abbr`, `small`, `time`, `cite`, `dfn`, `bdo`, `wbr`.
  - Layout and legacy tags: `figure`/`figcaption`, `center`, `font`, `marquee`.
  - Form controls: `button`, `input`, `form`.
- **Removed completely, [GH-API 2026-12-08]:**
  - Inline `<svg>…</svg>`, `<object>`, `<embed>` and `<audio>`.
  - `<map>`/`<area>`. Note: `usemap` survives on `<img>`, but the map it points to is gone, so image maps are impossible.
- **Escaped and shown as literal visible text, [GH-API 2026-12-08]:** `<iframe>`, `<script>` and `<style>`. The output is `&lt;iframe …&gt;`, which is the GFM "tagfilter" behaviour. Pasting them does not fail silently: the raw markup appears on the page.
- **Stripped attributes, [GH-API 2026-12-08]:**
  - Styling and data hooks: `style`, `class`, `data-*`, `aria-label`, `role`.
  - Event handlers such as `onerror`.
  - Image attributes: `loading`, `decoding`, and `srcset` on `<img>`. `srcset` only works on `<source>`.
  - Link attributes: `target` and `rel` on `<a>`. GitHub sets its own `rel="nofollow"` on external links.
  - Table and list attributes: `bgcolor` and `border` on `<table>`, `reversed` on `<ol>`.
- **Unsafe URLs are dropped, [GH-API 2026-12-08]:** a `data:` URI in `img src` loses its `src`, and a `javascript:` href is removed.
- **Rewriting, [GH-API 2026-12-08]:**
  - `id` and `name` get a `user-content-` prefix (`id="hero"` → `id="user-content-hero"`). In-page `href="#anchor"` links still work.
  - Every bare `<img>` that is not already inside an `<a>` or `<picture>` gets wrapped in `<a target="_blank" href="<image url>">` and receives `style="max-width: 100%;"`.
  - `<picture>` gets wrapped in a GitHub custom element, `<themed-picture data-catalyst-inline="true">`.
  - Tables get wrapped in `<markdown-accessiblity-table>`.
- **The docs list only a few supported elements.** GitHub's own syntax page names `<picture>`, `<sub>`, `<sup>`, `<ins>`, `<kbd>`, `<a name>`, `<br/>` and HTML comments. The full allowlist is not documented. — [GitHub Docs: Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- **Conflicting claim about `<img>` attributes.** A 2026 guide says only `src`, `longdesc`, `loading` and `alt` survive on `<img>`, apparently based on the open-source html-pipeline allowlist. — [PR Lens, Aug 2026](https://prlens.dev/guides/animated-svg-in-github-comments). This is **contradicted** by the GH-API test above: `width`, `height`, `align`, `title` and `hspace` survive, while `loading` is stripped. GitHub's production allowlist evidently differs from the open-source html-pipeline one.
- **Built-in table and image CSS on the live profile page, [LIVE 2026-12-08]:**
  - `.markdown-body table { width: max-content; max-width: 100%; display: block; overflow: auto }`.
  - Table cells get `border: 1px solid …; padding: 6px 13px`, and rows are striped (`tr:nth-child(2n)` gets a muted background).
  - `.markdown-body img { box-sizing: content-box; max-width: 100% }`.
  - `img[align=right]` gets `padding-left: 20px`, and `img[align=left]` gets `padding-right: 20px`.

### Inferences
- **Layout primitives are limited.** The only tools are alignment (`align`), floats (`<img align=left/right>` plus `<br clear="all">`), tables, `<details>`, and image sizing through `width`/`height`.
- **Tables cannot be made invisible.** `border` and `style` are stripped and GitHub's CSS draws cell borders and stripes, so a table always shows a visible grid. Avoid tables for pixel-perfect layouts; use inline images inside `<p align="center">` or `<div align="center">` instead.
- **`target="_blank"` cannot be forced on your own links.** Links open in the same tab. Only GitHub's auto-wrapped image links get `target="_blank"`.
- **A `<details>` block can serve as the only "state" control.** It can be used as an expander, a fake tab or a spoiler, and it can contain `<picture>`, links and images. It can start open via `open`.

### Gaps
- GitHub's production allowlist is not published. The lists above are empirical from one API render and could change without notice.
- Not tested: `<sup>`/`<sub>` wrapping images for fine alignment, `<a>` around `<details>`, and nested `<details>` inside table cells.

---

## 2. What works inside SVGs served as `<img>` (through camo or raw.githubusercontent.com)

### Takeaway
An SVG shown through `<img>` is a sealed, non-interactive document. These work inside it:
- CSS `@keyframes`, SMIL `<animate>`, `<foreignObject>` with HTML and CSS (Chrome), CSS animations inside `foreignObject`, and base64 `@font-face` fonts.
- `data:` URI images, `prefers-color-scheme`, `prefers-reduced-motion`, and width-based `@media` queries, which respond to the image's rendered size rather than the page's.

These do not work:
- Scripts, external resources (fonts, CSS or images loaded from URLs) and `:hover`/click inside the image.

For caching, camo passes the origin's `Cache-Control` through. raw.githubusercontent.com caches for 5 minutes.

### Cited Findings
- **Animations run, [CHROME 2026-12-08].** CSS `@keyframes` and SMIL `<animate>` both ran inside `<img>`. Screenshots caught interpolated in-between colours such as `(237,0,18)` and `(206,0,49)`, and later the final blue `(0,0,255)`. They were not frozen on the first frame.
- **`foreignObject` works, [CHROME 2026-12-08].** An XHTML `<div>` using `display:grid` and `linear-gradient` rendered inside `<img>`. A CSS animation inside the `foreignObject` also ran.
- **External resources are blocked; `data:` URIs are not, [CHROME 2026-12-08].** A nested `<image href="blue.svg">` was blocked: the red fallback stayed visible. The same image as a `data:image/svg+xml;base64` URI rendered.
- **Width media queries use the image's own size, [CHROME 2026-12-08].** `@media (max-width:100px)` inside the SVG matched when the `<img>` was 80 px wide and did not match at 160 px. One SVG file can therefore reflow its own layout for the width it is displayed at.
- **User preferences are visible inside the image, [CHROME 2026-12-08]:**
  - `@media (prefers-color-scheme: dark)` followed the browser/OS scheme: dark branch with OS dark mode, light branch when Chrome was forced to light.
  - `@media (prefers-reduced-motion: reduce)` matched when the reduced-motion preference was forced.
  - The browser does not pause animations by itself; the SVG has to opt out with that media query.
- **Embedded fonts survive GitHub's CSP headers, [CHROME 2026-12-08].** A 403 KB TTF embedded as a `data:font/ttf;base64` `@font-face` rendered inside `<img>` in three cases:
  - with no CSP;
  - with camo's header, `default-src 'none'; img-src data:; style-src 'unsafe-inline'`;
  - with raw.githubusercontent.com's header, `default-src 'none'; style-src 'unsafe-inline'; sandbox`.

  Nested `data:` images and `foreignObject` also still worked under the raw CSP. These CSP headers do not restrict SVG-as-image rendering in Chrome.
- **Response headers from GitHub's hosts, [LIVE 2026-12-08]:**
  - raw.githubusercontent.com serves SVG as `content-type: image/svg+xml` with `cache-control: max-age=300` and `content-security-policy: default-src 'none'; style-src 'unsafe-inline'; sandbox`.
  - `github.com/<o>/<r>/raw/<branch>/<path>` answers `302` with `cache-control: no-cache` to raw.githubusercontent.com.
- **The spec model.** SVG used as an image runs in "secure animated mode": declarative animation (SMIL and CSS) runs, while scripting and external references are disabled. The guide calls this "a browser rule rather than a GitHub rule". — [PR Lens guide](https://prlens.dev/guides/animated-svg-in-github-comments), citing the W3C SVG Integration spec.
- **Conflicting claim about frozen animations.** One post claims README SVG animations "freeze on their first frame" because `<img>` puts SVG in "secure static mode", and says "Chrome freezes CSS animations at the first keyframe inside `<img>`". — [DEV Community post](https://dev.to/shay_manor_428011eaece64a/svg-animations-in-a-github-readme-freeze-on-their-first-frame-2ao2). This is **contradicted** by the CHROME test above, where both CSS and SMIL advanced in Chrome 156, and by the spec reading in the PR Lens guide. The post's practical rule is still a good safety rule: "make every animation's first frame a valid final picture". Non-browser rasterisers and reduced-motion users may only ever see frame 0.
- **No hover or click inside images.** SVGs "can be animated purely with CSS such that they depend on user input (e.g. via :hover)", but GitHub Markdown only allows images, so user input cannot reach the SVG. — [GitHub Community discussion #151372](https://github.com/orgs/community/discussions/151372)
- **Camo does not touch the SVG's contents.** Inline `<svg>`, `<style>`, `<script>`, `iframe`, `object` and `foreignObject` are stripped from the Markdown, but camo "does not sanitize the file's contents". CSS and `foreignObject` must therefore live inside the referenced file. — [PR Lens guide](https://prlens.dev/guides/animated-svg-in-github-comments)
- **Camo's limits in its open-source code** — [camo server.coffee](https://github.com/atmos/camo/blob/master/server.coffee):
  - Default size limit `CAMO_LENGTH_LIMIT || 5242880` (5 MiB). Larger files return 404 "Content-Length exceeded".
  - `CAMO_SOCKET_TIMEOUT || 10` seconds and `CAMO_MAX_REDIRECTS || 4`.
  - The origin's `cache-control` is passed through, with `public, max-age=31536000` used when the origin sends none.
  - GitHub's production values are unpublished, per the [PR Lens guide](https://prlens.dev/guides/animated-svg-in-github-comments).
- **Camo's MIME allowlist in the open-source code** includes `image/svg+xml`, `image/webp`, `image/gif`, `image/png` and `image/jpeg`. It does **not** include `image/avif`. — [camo mime-types.json](https://github.com/atmos/camo/blob/master/mime-types.json)
- **Camo in production, [LIVE 2026-12-08]:**
  - A shields.io badge through camo returned `cache-control: max-age=432000, s-maxage=432000`, identical to the origin, via Varnish (`via: 1.1 varnish`). Camo mirrors the origin's caching.
  - An external WebP through camo returned `200 image/webp`.
- **Which URLs camo proxies, [GH-API 2026-12-08]:**
  - Rewritten to `camo.githubusercontent.com/<hmac>/<hex-encoded-url>`: external URLs, **including `*.github.io` GitHub Pages URLs**.
  - Left untouched (no camo): GitHub-owned hosts, namely `raw.githubusercontent.com`, `github.com/<o>/<r>/raw/...`, `github.com/user-attachments/assets/...` and `objects.githubusercontent.com`.
- **GitHub Pages caching, [LIVE 2026-12-08]:** Pages responded with `cache-control: max-age=600`.
- **GitHub's official fixes for stale camo images.** If you control the origin, make it return `Cache-Control: no-cache` for images. Or run `curl -X PURGE <camo-url>`, which "forces every GitHub user to re-request the image, so you should use it very sparingly". — [GitHub Docs: About anonymized URLs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-anonymized-urls)
- **Busting the cache with versioned URLs.** One practitioner serves every render with `immutable` caching and gives each version a new URL made from a truncated SHA-256 of the file's bytes. — [PR Lens guide](https://prlens.dev/guides/animated-svg-in-github-comments)
- **Stats-card caching example.** github-readme-stats sets `cache_seconds` (min 21600, max 86400 on the public instance) through the Cache-Control header so that camo and CDNs hold the cards. — [github-readme-stats README](https://github.com/anuraghazra/github-readme-stats)

### Inferences
- **Repo SVGs refresh in about 5 minutes.** For a cron that commits SVGs into the profile repo, relative paths and `raw.githubusercontent.com` URLs are not camo'd. A viewer sees a new SVG at most about 5 minutes (raw's `max-age=300`) after the commit, plus the README re-render. No camo purge is needed.
- **Versioned URLs force a fresh fetch.** Adding `?v=<hash>` or using a commit-SHA path changes the URL, so caches fetch it fresh. For camo'd URLs it also creates a new HMAC'd camo URL. The owner's existing "versioned image links" approach is the correct bust for camo'd hosts.
- **Pages-hosted images get camo plus Pages caching.** Images served from the GitHub Pages site go through camo, which mirrors Pages' `max-age=600`, so expect up to about 10 minutes of staleness. Serving SVGs from the repo instead (raw or relative) gives about 5 minutes and skips camo's 10 s timeout and 5 MiB-class limits.
- **Responsive and accessible variants without `<picture>`.** Size-based `@media` inside the SVG reacts to the image's rendered width. A single hero SVG can rearrange itself for the 293–846 px README column, for example by hiding labels or stacking elements. `@media (prefers-reduced-motion: reduce)` inside the SVG can stop animations for users who request it.
- **Font embedding works if you embed.** Custom typography is possible only by embedding the font, ideally a subset `woff2` in base64. Linking Google Fonts with `@import` or `url()` will not load inside `<img>`.
- **Interactivity has to come from outside the SVG.** Several `<a>`-wrapped slices give click regions. CSS cannot react to the pointer.

### Gaps
- Safari and Firefox were not tested. Safari has known `foreignObject` quirks. A community comment reports SVG-internal `prefers-color-scheme` misbehaving in Safari dark mode ([DEV Community thread](https://dev.to/grahamthedev/take-your-github-readme-to-the-next-level-responsive-and-light-and-dark-modes--3kpc)), but this is unverified.
- GitHub's production camo size limit, timeout and AVIF support are unpublished. The 5 MiB, 10 s and no-AVIF figures come from the open-source defaults only.
- No GitHub-specific maximum size for SVG files served from the repo via raw was found. The repo-relative path avoids camo, so the camo limit should not apply (inference).
- Whether raw.githubusercontent.com applies `max-age=300` to commit-SHA-pinned URLs as well was not checked.

---

## 3. Light/dark theme handling: `#gh-dark-mode-only` fragments vs `<picture>`

### Takeaway
`<picture><source media="(prefers-color-scheme: dark)">` is the officially documented and recommended method, and it is shown in GitHub's own profile-README quickstart. The `#gh-dark-mode-only`/`#gh-light-mode-only` fragments were deprecated and removed from the docs. Their CSS still ships on github.com in Dec 2026, but it only works in narrow cases. Do not build on them.

### Cited Findings
- **The current profile-README docs use `<picture>`.** GitHub's quickstart for profile READMEs instructs: "By using the HTML `<picture>` element with the `prefers-color-scheme` media feature, you can add an image that changes depending on whether a visitor is using light or dark mode". The markup it shows is `<source media="(prefers-color-scheme: dark)" srcset=…>`, then `<source media="(prefers-color-scheme: light)" …>`, then a fallback `<img>`. — [GitHub Docs: Quickstart for writing on GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github)
- **The old theme section is gone from the main syntax page.** The basic-syntax page no longer has the old "Specifying the theme an image is shown to" section. It only says "The `<picture>` HTML element is supported", and the docs source contains no `gh-dark-mode-only` text. — [GitHub Docs: Basic writing syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax); [docs source history](https://github.com/github/docs/commits/main/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md)
- **History.** The theme-context feature for Markdown images launched as a beta on 2022-05-19. — [GitHub Changelog 2022-05-19](https://github.blog/changelog/2022-05-19-specify-theme-context-for-images-in-markdown-beta/)
- **Evidence of the deprecation.** Projects later moved off the fragments after GitHub showed a "deprecation and removal warning". — [tailwindcss PR #9606](https://github.com/tailwindlabs/tailwindcss/pull/9606); [ddev PR #5511](https://github.com/ddev/ddev/pull/5511)
- **Tooling has dropped them too.** The `strip-gh-theme-links` npm package says its last version supporting the hash fragments was v3. — [npm: strip-gh-theme-links](https://npmjs.com/package/strip-gh-theme-links)
- **GitHub blog guidance.** A GitHub Blog article from Apr 18, 2025 recommends the same `<picture>` pattern and does not mention the fragments. — [GitHub Blog](https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/)
- **The fragment CSS still ships, [LIVE 2026-12-08].** github.com's current global stylesheet still contains rules like `:root[data-color-mode=light] .readme [href$=\#gh-dark-mode-only]{display:none}`. Equivalent rules exist for `.entry-content` and `.comment-body`, plus `@media (prefers-color-scheme: …)` variants for `data-color-mode=auto`. The selectors match **`href`**, not `src`. — [github.githubassets.com global CSS](https://github.githubassets.com/assets/global-007b689e12d361d7.css) (hashed filename, changes per deploy)
- **What happens to fragments in rendered HTML, [GH-API 2026-12-08]:**
  - A relative image `assets/c.svg#gh-dark-mode-only` is auto-wrapped in `<a href="assets/c.svg#gh-dark-mode-only">`, so the CSS selector can match.
  - An external image with the fragment is wrapped in `<a href="https://camo.githubusercontent.com/…/<hex>">`. The fragment is hex-encoded, so the selector **cannot** match.
- **GitHub adds its own wrapper around `<picture>`, [GH-API 2026-12-08].** GitHub wraps `<picture>` in a `<themed-picture>` custom element, which is lazy-loaded as the `lazy-element-themed-picture` JS chunk on github.com.

### Inferences
- **Fragments break in two common cases** (based on the `href$=` selector and the API output). They only work for repo-relative or GitHub-hosted images that GitHub auto-wraps. They fail for camo'd external images, and for images you wrap in your own `<a>`, because no wrapper href ends with the fragment.
- **A possible fragment side effect (untested).** Ending any link's `href` with `#gh-dark-mode-only` should hide that whole link, image included, in light mode. That would give theme-conditional clickable slices. It relies on deprecated CSS that could be removed at any time.
- **`<picture>` vs SVG-internal theming may disagree.** `<themed-picture>` most likely exists to make `<picture>` follow the user's *GitHub* theme setting. In contrast, `prefers-color-scheme` *inside* an SVG follows the browser/OS (see [CHROME] in Q2). If a user sets GitHub to dark while the OS is light, a single SVG with internal media queries could show the light variant on a dark page. Separate light and dark files in `<picture>` are the safer choice for theme correctness.
- **Each slice needs its own `<picture>`.** With sliced clickable heroes, every slice should be `<a><picture><source dark><source light><img></picture></a>`. Desktop/mobile swapping can be combined in the same `<picture>`, for example `media="(max-width: 700px) and (prefers-color-scheme: dark)"`, because the `media` value is kept verbatim.

### Gaps
- The exact behaviour of `<themed-picture>` could not be verified: the chunk URL returned 404 when fetched directly. Whether it rewrites `prefers-color-scheme` to match the GitHub theme setting when that differs from the OS is inferred, not confirmed.
- No dated official removal notice for the fragments was found. They are deprecated in practice, but the CSS still exists.

---

## 4. Animated formats and video: GIF, APNG, WebP, animated SVG, MP4/MOV

### Takeaway
For an autoplaying, looping hero, use animated SVG: it is the smallest, scales sharply, can theme itself and has no autoplay restriction. Animated WebP or GIF is the raster fallback. Uploaded MP4/MOV/WebM files render only as a click-to-play player: `autoplay` and `loop` are stripped.

### Cited Findings
- **Upload formats and size limits.** Images: PNG, GIF, JPEG, SVG. Videos: `.mp4`, `.mov`, `.webm`, with H.264 recommended because "Video codec compatibility is browser specific". Limits: "10MB for images and gifs"; videos 10 MB on free plans and 100 MB on paid plans. — [GitHub Docs: Attaching files](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files)
- **Videos bypass camo.** Videos get anonymized URLs "but they are not processed through Camo. GitHub hosts them directly". — [GitHub Docs: About anonymized URLs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-anonymized-urls)
- **`<video>` attributes, [GH-API 2026-12-08].** The tag survives with `src`, `muted` and `controls`. `autoplay` and `loop` are **stripped**. Raw output: `<video src="…" muted="" controls=""></video>`.
- **Community reports agree.** GitHub strips `autoplay`, `loop` and `poster` while keeping `src`, `controls`, `muted`, `width` and `height`. A user-attachments URL on its own line renders as a player that does not autoplay. Animated WebP or AVIF are suggested for autoplaying loops. — [ReelMint blog](https://reelmint.io/blog/add-video-to-github-readme); [video-in-github-markdown repo](https://github.com/george-hawkins/video-in-github-markdown)
- **A known workaround lives off GitHub.** Some projects leave the README as is and have their GitHub Pages site inject an autoplaying, muted, looping `<video>` for the same user-attachments asset. — [crftwr/xefm PR #705](https://github.com/crftwr/xefm/pull/705)
- **Format support through camo:**
  - External animated WebP returns `200 image/webp` through camo [LIVE 2026-12-08].
  - Camo's open-source allowlist includes `image/gif`, `image/png` (which covers APNG, since APNG is served as `image/png`) and `image/webp`, but **not** `image/avif`. — [camo mime-types.json](https://github.com/atmos/camo/blob/master/mime-types.json)
  - AVIF served from raw.githubusercontent.com is not camo'd and returned `200 image/avif` [LIVE 2026-12-08].
- **Animated SVG runs inside `<img>`.** CSS and SMIL animation work there, see [CHROME] in Q2 and the [PR Lens guide](https://prlens.dev/guides/animated-svg-in-github-comments).

### Inferences
- **Trade-offs by format:**
  - **Animated SVG:** vector, smallest for UI or terminal-style motion, can theme itself, keeps text sharp at any width. Raster content inside it bloats it.
  - **GIF:** 256 colours, large files, universally supported.
  - **APNG:** full colour plus alpha, larger than WebP.
  - **Animated WebP:** good compression, alpha, plays everywhere modern.
  - **Animated AVIF:** best compression. Keep it repo-hosted, because external AVIF through camo may fail on the allowlist.
  - **MP4:** best compression for video-like content, but click-to-play only. Useless as an ambient hero.
- **Respect reduced motion two ways.** `<picture><source media="(prefers-reduced-motion: reduce)" srcset="static.svg">` should work, because `media` strings are kept verbatim [GH-API], so reduced-motion users can get a static frame. An SVG-internal `@media (prefers-reduced-motion)` also works [CHROME].
- **Plan for the 10 MB ceiling.** Keep every animated asset well below about 5 MB. That is the open-source camo default, and GitHub's upload limit for images and GIFs is 10 MB.

### Gaps
- It was not verified first-hand whether user-attachments `<video>` players render on the **profile page** specifically, as opposed to repo READMEs and issues. Nothing found suggests they don't, but there is no direct confirmation.
- Whether GitHub's production camo proxies external `image/avif` was not tested.

---

## 5. GitHub-native renderers: Mermaid, GeoJSON/TopoJSON, STL, math and others

### Takeaway
Mermaid, GeoJSON, TopoJSON and ASCII STL fenced blocks all render as client-side iframes from `viewscreen.githubusercontent.com`. Math (`$…$`, `$$…$$`), alerts (`> [!NOTE]`), footnotes and emoji shortcodes are also processed. They all render in `.md` files, so a profile README should get them. They cannot be styled or linked like images, and they need JavaScript.

### Cited Findings
- **Docs.** "Diagram rendering is available in GitHub Issues, GitHub Discussions, pull requests, wikis, and Markdown files". Mermaid covers flow charts, sequence diagrams, pie charts "and more". GeoJSON and TopoJSON give interactive maps, and ASCII STL gives interactive 3D models. "You may observe errors if you run a third-party Mermaid plugin". To check the Mermaid version GitHub uses, put an `info` block inside a mermaid fence. — [GitHub Docs: Creating diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- **How the diagram blocks render, [GH-API 2026-12-08].** `mermaid`, `geojson`, `topojson` and `stl` fences each become `<section class="js-render-needs-enrichment" data-host="https://viewscreen.githubusercontent.com" data-src="https://viewscreen.githubusercontent.com/markdown/<type>" data-type="<type>">`. Each holds a hidden raw `<pre>` fallback and a spinner with `min-height:100px`. They are rendered later in an iframe by JavaScript.
- **Math, [GH-API 2026-12-08].** `$E=mc^2$` becomes `<math-renderer class="js-inline-math">`, which is rendered client-side.
- **Alerts, [GH-API 2026-12-08].** `> [!NOTE]` becomes `<div class="markdown-alert markdown-alert-note">` with a GitHub-generated Octicon SVG. That is the only way an inline `<svg>` appears in rendered output.
- **Footnotes and alerts in the docs.** Footnotes render at the bottom. Alerts come in five types (NOTE, TIP, IMPORTANT, WARNING, CAUTION), and "Alerts cannot be nested within other elements". — [GitHub Docs: Basic writing syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

### Inferences
- **Creative uses:**
  - A Mermaid `gitGraph` diagram gives a native, theme-aware "branch graph", relevant to a branch concept, though with no custom styling beyond Mermaid's own options.
  - A `topojson`/`geojson` block can show an interactive map, for example of location or travel.
  - An `stl` block can hold a rotatable 3D logo, but only ASCII STL, so files are verbose.
  - Math can be used for typographic flourishes.
  - Alerts can serve as coloured callout boxes. They are the only native coloured boxes, since there is no other way to colour backgrounds.
- **Not suitable for a hero.** The renderers load late (spinner first), need JS (so not in raw or mobile contexts), cannot be wrapped in a link, and get GitHub's fixed iframe chrome. Pixel-designed SVG banners remain the better hero.

### Gaps
- Not confirmed live on a profile page, beyond the docs saying "Markdown files": whether viewscreen iframes, especially STL and GeoJSON, render in the profile README and in the GitHub Mobile app.
- Not documented whether Mermaid `click` and link directives are allowed, or which Mermaid theme or `%%{init}%%` options are honoured.

---

## 6. Interactivity tricks: image maps, slices, details, issue/Actions games, serverless images

### Takeaway
- **Clickable regions.** The only option is separate `<a><img></a>` pieces. Image maps are stripped.
- **State.** `<details>` is the only toggle. Anything else must round-trip through GitHub, using a prefilled issue link or URL into an Actions workflow, then a commit and an image refresh. Expect seconds to minutes of latency.
- **Dynamic images.** External endpoints like Vercel work through camo, but they are fragile: 10 s timeout, rate limits and outages. Pre-rendering into the repo via Actions is the robust path.

### Cited Findings
- **Image maps are not possible, [GH-API 2026-12-08].** `<map>`/`<area>` are removed, while `usemap` survives uselessly on `<img>`.
- **Link handling, [GH-API 2026-12-08]:**
  - An image inside your own `<a href>` is not re-wrapped, so per-slice links work.
  - GitHub adds `style="max-width:100%"` to images.
  - `target` is stripped.
  - External links get `rel="nofollow"`.
- **`<details>` and in-page anchors, [GH-API 2026-12-08].** `<details open><summary>` survives. `<a name="x">` becomes `user-content-x`, and `href="#x"` links still work for in-README navigation.
- **Issue-driven games, e.g. readme-chess.** A link opens a pre-filled GitHub Issue. That triggers an Actions workflow which reads the issue title, applies the move and commits the updated board to the profile. Older projects may need fixes. — [readme-chess](https://www.github.com/marcizhu/readme-chess) (from search results); [chess-action](https://github.com/cschleiden/chess-action) (push/PGN-driven variant, with a concurrency caveat)
- **Actions `issues` and `issue_comment` triggers.** `issues` supports `opened`, `edited`, `closed`, `labeled` and more. Without `types`, it also fires for `status_changed`, so list the types explicitly. `issue_comment` fires for issues and PRs (filter on `github.event.issue.pull_request`) and only if the workflow is on the default branch. — [GitHub Docs: Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- **Cron limits** — [GitHub Docs: Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows):
  - "The shortest interval you can run scheduled workflows is once every 5 minutes".
  - Runs "can be delayed during periods of high loads", especially at the start of every hour, and "some queued jobs may be dropped".
  - Schedules run only on the default branch.
  - "In a public repository, scheduled workflows are automatically disabled when no repository activity has occurred in 60 days."
  - Events triggered by `GITHUB_TOKEN` (other than `workflow_dispatch`/`repository_dispatch`) do not create new workflow runs.
- **Serverless image endpoints are fragile.** "The public Vercel instance … is best-effort and can be unreliable due to rate limits and traffic spikes". The maintainers recommend self-hosting or the GitHub Actions workflow that writes static SVGs into the profile repository, citing the GitHub API's limit of "5k requests per hour". — [github-readme-stats README](https://github.com/anuraghazra/github-readme-stats)
- **Observed outage, [LIVE 2026-12-08].** A `HEAD` request to the public github-readme-stats endpoint returned **HTTP 503**, and the same image through camo returned **HTTP 502** with `cache-control: no-cache, no-store, private, must-revalidate`. That is a broken image for every viewer at that moment.
- **Camo's open-source timeout is short.** The default socket timeout is 10 s, so slow cold-start serverless functions risk broken images. — [camo server.coffee](https://github.com/atmos/camo/blob/master/server.coffee)

### Inferences
- **Viable interaction patterns for an existing cron-plus-SVG setup:**
  - **Click a region.** Use more slices: grid slices in rows, each `<a><picture>…</picture></a>`, links pointing to repos, Pages anchors or prefilled `issues/new?title=…` URLs.
  - **"Choose your path" / visitor input.** Prefilled-issue links let a visitor "vote", "move" or "pick a branch". A workflow on `issues: [opened]` regenerates the SVG and commits it. The visitor sees the result after the Action runs, plus up to about 5 minutes of raw caching. Use `GITHUB_TOKEN` commits: they won't cascade-trigger other workflows.
  - **Expanders.** Use `<details>` with a `<summary>` containing a small image or text, revealing a larger `<picture>` panel. This is good for per-branch detail without leaving the page.
  - **Deep links to Pages.** The Pages site can host the truly interactive version (JS, hover, real image maps), with README slices linking to `https://<user>.github.io/#branch-x`.
- **Avoid gaps between slices.** Put no whitespace or newlines between adjacent `<a>` tags on the same line, and give each slice an explicit `width` attribute. Whitespace between inline images becomes visible gaps. This is common practice, not a GitHub-specific test.
- **The 15-minute cron risks drift and the 60-day shutdown.** Delays at the top of the hour suggest scheduling at off-minutes (e.g. `7,22,37,52 * * * *`). The docs do not define whether bot commits count as "repository activity" for the 60-day rule (see Gaps).

### Gaps
- Not documented: whether commits made by `github-actions[bot]` count as "repository activity" that prevents the 60-day auto-disable.
- No primary source was found on GitHub's own rate limiting of camo fetches per image.
- The readme-chess mechanics come from search-result summaries. Its workflow source was not read.

---

## 7. Width and responsive behaviour: content column on desktop and mobile; mobile app quirks

### Takeaway
The profile README column is at most **846 px** wide (viewport ≥ 1280 px). It shrinks in steps that jump around: it is **wider** on a 767 px viewport (685 px) than on a 768 px one (398 px), because GitHub's sidebar layout switches on at 768 px. `<picture>` media queries evaluate against the **viewport**, not the column. Images scale down via `max-width:100%`, with no `height:auto`, so an `<img>` that sets both `width` and `height` can distort.

### Cited Findings
- **Measured content width of `article.markdown-body` on a public github.com user profile, signed-out Chromium, [LIVE 2026-12-08]:**

  | Viewport (px) | Column (px) |
  |---|---|
  | 375 | 293 |
  | 414 | 332 |
  | 767 | 685 |
  | 768 | 398 |
  | 1011 | 641 |
  | 1012 | 578 |
  | 1150 | 716 |
  | 1280 | 846 |
  | 1440 | 846 |
  | 1920 | 846 |

  The article carries the classes `markdown-body entry-content container-lg f5`, and the widest image measured 845.99 px at 1280.
- **CSS on the live page, [LIVE 2026-12-08]:** `.markdown-body img { box-sizing: content-box; max-width: 100% }`, with no `height:auto` rule found. `img[align=left]` and `img[align=right]` get 20 px side padding.
- **Rendered images get an inline `max-width` too, [GH-API 2026-12-08].** Every rendered `<img>` also gets `style="max-width: 100%;"`.
- **Third-party measurement for repo pages.** A 2025 blog measured about **830 px** for the README in repository view and about 1012 px in the Markdown file view. That was the repo page, not the profile. — [wh0.github.io, "Readme banner sizing", May 2025](https://wh0.github.io/2025/05/18/banner-width.html)
- **Mobile app (old report).** A GitHub staff reply in an old community thread said `img` `width`/`height` attributes "were actually not supported on mobile at the moment". — [GitHub Community (legacy forum)](https://github.community/t/image-on-readme-won-t-show-in-app/176232) (old; current status unknown)
- **The docs give no width figure.** GitHub's docs do not publish a profile README width; the quickstart only calls the banner a "responsive image". — [GitHub Docs: Quickstart](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github)

### Inferences
- **The column follows a stepwise formula**, derived from the measurements:

  | Viewport | Column width |
  |---|---|
  | below 768 px | viewport − 82 px |
  | 768–1011 px | viewport − 370 px |
  | 1012–1279 px | viewport − 434 px |
  | 1280 px and above | capped at 846 px |
- **Design the desktop hero at 846 px** of CSS width, exported at 2× (1692 px) for raster images, or as SVG with `width="100%"`.
- **A `(max-width: 700px)` breakpoint misses tablets and small laptops.** At viewports of 768–1011 px the column is only 398–641 px, but `(max-width:700px)` does not match, so the *desktop* art is squeezed to roughly 400–640 px. Mitigations:
  - Use breakpoints that mirror GitHub's steps, e.g. a mobile source for `(max-width: 767px)` and a "narrow-desktop" source for `(min-width: 768px) and (max-width: 1279px)`.
  - Or make the SVG reflow itself with internal `@media (max-width: …)`, which responds to the image's actual rendered width [CHROME Q2].
- **Slices with fixed pixel widths can wrap onto new lines.** When the column narrows below their combined width, slices break apart. Use percentage widths (`width="33%"`) on each slice, or a single `<picture>` per row, so rows scale together. Because each slice scales by `max-width`, avoid setting `height`, or the aspect ratio distorts.
- **On mobile the column is about 293–332 px.** Text inside a desktop SVG scaled to about 35% becomes unreadable, which supports keeping the separate mobile art.

### Gaps
- GitHub Mobile (iOS/Android) native app rendering of profile READMEs could not be tested. Unknown in 2026: support for `<picture>`, `media` queries, `prefers-color-scheme`, `<details>`, animated SVG and viewscreen renderers. The only source is an old staff comment about `width`/`height`.
- Measurements were taken signed out. A signed-in profile page could differ slightly, for example from extra sidebar widgets, but it uses the same layout classes.
- Column widths can change with any GitHub UI redesign, so re-measure before final art production.
