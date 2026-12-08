# 2025-2026 visual design trends for developer portfolios and how they translate to a GitHub profile README header in SVG

Scope note: research done 2026-12-08. Roundup and trend articles in this space come mostly from vendor blogs (Hostinger, IONOS, Elementor, Webflow, Figma's resource library), and none of them publishes usage data. Treat "trend" claims as editorial signals, not measurements. Design galleries (minimal.gallery, Awwwards) could be fetched, but the fetched text gives no style descriptions, so example sites below come from articles that describe them. Anything dated before 2025 is marked **[older]**.

## Q1. Which design languages dominate 2025-2026 developer and personal sites, with live examples?

### Takeaway
Two families dominate. The first is restrained "engineer-coded" looks: monochrome minimal, dark Linear-style gradients, retro-minimalism (dithering + monospace + brutalism), ASCII and terminal, and data-dense dashboards. The second is louder "designer-coded" looks: OS-desktop metaphors, 3D and immersive sites, bento grids, Liquid Glass, collage and hand-drawn, Y2K and retrofuturist colour. For a README header, the strongest 2025-2026 signal that is also SVG-friendly is retro-minimalism (dithering, monospace, ASCII) layered on a monochrome minimal base.

### Cited Findings

**General 2026 trend lists (vendor sources)**
- Figma's 2026 trend list covers 3D/immersive, experimental navigation, vibrant Y2K/retro palettes ("saturated brights, neon gradients"), bold typography (oversized headlines, kinetic lettering, variable fonts), dark mode, motion design, gamification, neumorphism, retrofuturism (neon accents, chrome, pixel art), maximalism, collage (hand-drawn fonts, torn textures), neo-brutalism / "anti-design", and sustainable design — [Figma resource library](https://www.figma.com/resource-library/web-design-trends/)
- Hostinger says bold, oversized fonts will dominate in 2026, and IONOS calls bold, distinctive fonts a key element — [Hostinger](https://www.hostinger.com/my/tutorials/?p=93833); [IONOS](https://www.ionos.com/digitalguide/websites/web-design/webdesign-trends.md)
- IONOS says 3D effects give sites a "tactile, almost plastic look", and that retro images and pixel elements are returning — [IONOS CA](https://www.ionos.ca/digitalguide/websites/web-design/webdesign-trends/); [IONOS UK](https://www.ionos.co.uk/digitalguide/websites/web-design/webdesign-trends.md)
- Webflow's "8 web design trends to watch in 2026" lists ASCII art on a design-tool homepage under "proprietary visual treatments". This comes from the search snippet only: the page failed to fetch with a header overflow error — [Webflow](https://webflow.com/blog/web-design-trends-2026)
- A 2026 developer-portfolio guide recommends that a minimal personal site be single- or two-page, use a "dark or neutral background" and "monospace or sans-serif fonts", with "no stock photos, no generic hero illustrations". It treats a GitHub profile README with pinned repos as a portfolio type in its own right — [DEV Community, 2026](https://dev.to/_d7eb1c1703182e3ce1782/best-developer-portfolio-examples-2026-2d8m)
- 2025 developer-portfolio roundups put Bruno Simon's 3D interactive site first as the example of "interactive and playful design" — [Elementor](https://elementor.com/blog/best-web-developer-portfolio-examples/); [Colorlib](https://colorlib.com/wp/developer-portfolios/)

**Direction 1: Monochrome minimal / "quiet engineer"**
- Look: single column or two columns, a neutral or dark background, one sans or mono family, no hero imagery — [DEV Community, 2026](https://dev.to/_d7eb1c1703182e3ce1782/best-developer-portfolio-examples-2026-2d8m)
- Example: brittanychiang.com is a widely cloned engineer portfolio. Its footer says "Built with Next.js and Tailwind CSS… All text is set in the Inter typeface". It has stacked About, Experience, Projects and Writing sections — [brittanychiang.com](https://brittanychiang.com/)
- Example: monospace portfolio templates from Vercel/v0 designers — [portfolio-template.v0.build](https://portfolio-template.v0.build/), [ragojose.v0.build](https://ragojose.v0.build/), [p.cv](https://p.cv/) (cited as examples by [UX Tools](https://uxtools.kit.com/posts/rise-of-a-visual-design-trend-retro-minimalism))

**Direction 2: Retro-minimalism (dithering + monospace + brutalism)**
- UX Tools defines retro-minimalism as "dithering, monospace typefaces, and brutalist design principles". Its traits: monospace type for rhythm and "technical authenticity" (it warns that monospace "falls flat" in body copy), high contrast, and dithered imagery that suggests extra shades and evokes CRTs and early pixel art. Published about late 2024, framed as "heading into 2025" — [UX Tools](https://uxtools.kit.com/posts/rise-of-a-visual-design-trend-retro-minimalism)
- Examples named there: [unit.software](https://unit.software) (high-contrast brutalism), [Mainfra.me](https://Mainfra.me), [sams-receipt.vercel.app](https://sams-receipt.vercel.app/), [ditherface.com](https://ditherface.com) (dithered portraits) — [UX Tools](https://uxtools.kit.com/posts/rise-of-a-visual-design-trend-retro-minimalism)
- In January 2026 Codrops published a deep dive on Efecto ([efecto.app](https://efecto.app/)), a real-time ASCII and dithering WebGL tool. It describes the dithered look as one that "feels both old and new". It covers the Floyd-Steinberg, Atkinson ("crunchy", higher-contrast, original-Macintosh look) and Jarvis-Judice-Ninke algorithms, plus 8 ASCII styles (standard, dense, minimal, blocks, braille, technical, matrix, hatching) and CRT effects (scanlines, curvature, chromatic aberration, vignette) — [Codrops](https://tympanus.net/codrops/2026/01/04/efecto-building-real-time-ascii-and-dithering-effects-with-webgl-shaders)
- Animated dithered backgrounds are described as old-school, low-resolution black-and-white dot animations — [MindStudio](https://mindstudio.ai/blog/ai-dithering-effect-website-tutorial)
- **[older]** CodePen's "Dithering is a vibe" (May 2023) shows the trend predates 2025 — [CodePen blog](https://blog.codepen.io/2023/05/08/chris-corner-dithering/)
- Terminology caveat: a Hacker News commenter argues that many "dithered" effects are really halftone — [HN](https://news.ycombinator.com/item?id=49993857)

**Direction 3: ASCII / ANSI / terminal**
- A 2025 year-end roundup lists ASCII art as a nostalgic trend bringing text-based visuals to the web — [DEV Community](https://dev.to/sladjan_ilic_6d189877cfd6/unusual-web-design-trends-in-2025-reimagined-by-me-m4k)
- README tooling for this look exists today:
  - ProfileKit's `/api/terminal` makes a pure-SVG terminal window with auto-typed commands. It reports CSS and SMIL animation verified through GitHub's Camo proxy, with no JS — [ProfileKit](https://github.com/newtria/ProfileKit)
  - readme-typing-svg makes typewriter text — [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg)
  - svg-term-cli converts asciinema recordings to animated SVG — [svg-term-cli](https://github.com/jab/svg-term-cli)
  - github-readme-terminal makes retro terminal GIFs — [github-readme-terminal](https://github.com/x0rzavi/github-readme-terminal)
  - liamg's Action regenerates a terminal GIF on a schedule — [github-profile-terminal-action](https://www.github.com/liamg/github-profile-terminal-action)

**Direction 4: Dark "Linear-style" gradient / glow**
- The look: dark background, linear gradients, blurs, "streaking light effects" and micro-motion. The term comes from Linear. Its founder reportedly chose a dark background, dark-gray Inter and a purple gradient sphere so the site would look professional to engineers, modelled on dark coding environments — [UX Collective Bootcamp](https://bootcamp.uxdesign.cc/the-rise-of-linear-style-design-origins-trends-and-techniques-4fd96aab7646); [LogRocket](https://blog.logrocket.com/ux-design/linear-design)
- A 2026 article argues that the style has become the default output of AI design tools, so many new sites look alike. Another critique says the trend risks monotony — [buildmvpfast, 2026](https://www.buildmvpfast.com/blog/linear-aesthetic-tokens-density-keyboard-first-ux-2026); [Anthony Hobday critique, 2023, older](https://anthonyhobday.com/blog/20230119.html)
- Example: [linear.app](https://linear.app) (live product site; see the [SaaSFrame capture](https://www.saasframe.io/examples/linear-landing-page))

**Direction 5: Glassmorphism / Apple Liquid Glass**
- Apple introduced Liquid Glass with iOS 26 in 2025 and the style spread quickly. Glassmorphism itself dates to about 2020 (macOS Big Sur) — [DEV Community](https://dev.to/designmonks/why-the-liquid-glass-ui-trend-is-getting-so-much-attention-374l); [Cygnis](https://cygnis.co/blog/implementing-liquid-glass-ui-react-native/)
- On the web it is approximated with CSS `backdrop-filter` and semi-transparent fills. The caveats are slower sites, poorer readability and contrast, and the risk of looking dated within a year — [Rocking Tech, Dec 2025](https://rockingtech.co.uk/blog/liquid-glass-web-design-2025); [Land of Coder](https://blog.landofcoder.com/?p=33871)
- Creative Bloq ran a piece urging designers to stop the "Apple-inspired obsession with glass UI" (judged from the headline; not fetched) — [Creative Bloq](https://www.creativebloq.com/web-design/ux-ui/its-time-to-stop-the-apple-inspired-obsession-with-glass-ui-before-it-starts)

**Direction 6: "OS desktop" metaphor**
- PostHog rebuilt posthog.com as a desktop-style environment where every page is a draggable window. It has a traditional website mode for mobile. The rebuild took under a month. Reception was mixed but drew a lot of attention ("fun to drag the windows and icons around"; compared to old Windows) — [PostHog: Why our website looks like an OS](https://posthog.com/blog/why-os); [PostHog site architecture](https://posthog.com/handbook/engineering/posthog-com/technical-architecture); [Developer-led Substack](https://developerled.substack.com/p/i-went-everywhere-on-posthogs-new)
- ryOS is a web desktop with System 7, Aqua and Windows XP themes and a built-in terminal — [ryOS README](https://cdn.jsdelivr.net/gh/ryokun6/ryos@main/README.md). There are open-source personal-site desktops too: [os9](https://github.com/siddhartha77/os9) (a Mac OS 9 theme configured through JSON) and [web-computer](https://github.com/beee33/web-computer) (with a fake boot sequence)

**Direction 7: Bento grid**
- The style is traced to Apple promo spec grids (the origin is disputed). Most developer examples are templates: [Framer BentoX](https://www.framer.com/templates/bentox/), [Astro Bentofolio](https://astro.build/themes/details/bentofolio-premium-astro-portfolio-template/), and an MIT Astro 6 + Tailwind v4 repo, [meggnotec/grid](https://github.com/meggnotec/grid) — [freeCodeCamp](https://www.freecodecamp.org/news/bento-grids-in-web-design/); [UX Collective Bootcamp](https://bootcamp.uxdesign.cc/web-design-trend-bento-box-95814d99ac62)
- Caveats: the grid can restrict creativity when content lacks variation, and making it work on mobile is "a headache" — [freeCodeCamp](https://www.freecodecamp.org/news/bento-grids-in-web-design/); [DEV Community](https://dev.to/velox-web/how-to-build-a-responsive-bento-grid-with-tailwind-css-no-masonryjs-3f2c)

**Direction 8: Bold / kinetic typography**
- The look: oversized hero headlines, type layered over imagery, kinetic lettering, and variable fonts that respond to interaction. Examples: [glossier.com](https://www.glossier.com/), [samsung.com/us](https://www.samsung.com/us/) — [Figma](https://www.figma.com/resource-library/web-design-trends/)
- Awwwards keeps a "typography-heavy design" collection — [Awwwards](https://www.awwwards.com/typography-heavy-design.html)

**Direction 9: Swiss / International Typographic Style / editorial grid**
- Traits: a mathematically constructed grid, asymmetric layouts and sans-serif type. Suggested faces: Inter (UI and body), Archivo (editorial Swiss) and IBM Plex Sans (institutional) — [UX Planet / Justinmind](https://www.justinmind.com/blog/swiss-style-web-design-everything-you-need-to-know/); [daisyUI trends: Swiss style](https://trends.daisyui.com/trend/swiss-style/)
- A 2026 piece argues for a "precision turn" back to minimalist, geometric design — [Studio 2AM](https://studio2am.co/blogs/news/the-precision-turn-why-minimalist-geometric-design-is-reasserting-itself-in-2026)
- I found no source naming Swiss editorial specifically as a 2025 trend. Search results only show it next to the broader "bold type" trend. See Gaps.

**Direction 10: Neo-brutalism / anti-design**
- Figma 2026 describes neo-brutalism as "raw, unpolished, unconventional compositions" and names Balenciaga, Diesel and Mailchimp (no URLs) — [Figma](https://www.figma.com/resource-library/web-design-trends/)
- Developer-facing example: [unit.software](https://unit.software) (high-contrast brutalism) — [UX Tools](https://uxtools.kit.com/posts/rise-of-a-visual-design-trend-retro-minimalism)

**Direction 11: Generative / flow-field art**
- Flow fields (Perlin or simplex noise vector fields) are a standard generative-art technique. The reference essay is Tyler Hobbs' **[older, about 2020]** — [tylerxhobbs.com](https://tylerxhobbs.com/words/flow-fields); [FlowingData 2020, older](https://flowingdata.com/2020/01/30/flow-fields-a-generative-art-tool)
- Ready-made hero backgrounds exist as components — [21st.dev flow-field background](https://21st.dev/@jahed/components/flow-field-background.md); [Framer flow-field particles](https://www.framer.com/marketplace/components/flow-field-particles/)
- A developer site uses seeded generative art for each post's Open Graph image, a pattern close to a generated README header — [matthewstrom.com](https://matthewstrom.com/writing/generative-art-og-images)
- I found no source dating flow fields as a specifically 2025-2026 trend. The search tool itself said so.

**Direction 12: Hand-drawn / sketch / collage**
- Figma 2026 lists collage: scrapbook cutouts, stickers, "expressive, hand-drawn fonts", torn textures. Example: [ensemblelapalatine.com](https://www.ensemblelapalatine.com/) — [Figma](https://www.figma.com/resource-library/web-design-trends/)
- Developer-native version: the Excalidraw aesthetic. Excalifont, the successor to Virgil, is OFL-1.1 — [Excalifont](https://plus.excalidraw.com/excalifont); [Virgil repo](https://github.com/excalidraw/virgil)

**Direction 13: Retrofuturism / pixel / Y2K colour**
- Retrofuturism: futuristic fonts, neon accents, sci-fi gradients, chrome and pixel art — [Figma](https://www.figma.com/resource-library/web-design-trends/). Pixel elements are back — [IONOS UK](https://www.ionos.co.uk/digitalguide/websites/web-design/webdesign-trends.md)
- Departure Mono is an OFL monospaced pixel font "inspired by the constraints of early command-line and graphical user interfaces", by Helena Zhang (covered by kottke in Sep 2024) — [AUR listing](https://aur.archlinux.org/packages/otf-departure-mono); [kottke](https://kottke.org/24/09/departure-mono); [departuremono.com](https://departuremono.com/)

**Direction 14: Data-ink / GitHub-native data (charts, contribution graphs)**
- Generated, scheduled data SVGs are an established README genre: lowlighter/metrics, Platane/snk (contribution-graph snake) and github-readme-stats (themes such as `tokyonight`) — [DEV Community 2026](https://dev.to/flyingsquirrel0419/your-github-profile-readme-is-boring-heres-how-to-fix-it-with-svg-and-github-actions-3pim); [metrics](https://github.com/lowlighter/metrics); [snk](https://github.com/Platane/snk); [github-readme-stats](https://github.com/anuraghazra/github-readme-stats)
- In 2026 SaaS dashboards are moving toward "minimal chrome, higher information density, and dark-first designs" — [DEV Community, 2026](https://dev.to/thekitbase/saas-dashboard-design-trends-in-2026-with-examples-121m)

### Inferences
- **Recommended shortlist for a README header**, ranked by 2025-2026 currency × SVG-friendliness × professional tone:
  1. Retro-minimalism (dither + mono)
  2. Terminal / ANSI (restrained)
  3. Monochrome minimal + one accent
  4. Data-ink (git graph, uptime strips, sparklines)
  5. Swiss editorial grid with mono metadata
  6. Generative flow-field band
  7. Linear-style dark glow (dark theme only)
  8. OS-desktop window chrome (a single window, not a full desktop)

  Bento, Liquid Glass, 3D/isometric, maximalism and collage are fashionable, but they either don't survive an `<img>` SVG well or read as designer-playful.
- The 2026 guide's "dark/neutral bg + mono/sans + no stock imagery" advice, Linear's "dark Inter to look professional to engineers", and the retro-minimalism "technical authenticity" framing all point the same way: restraint plus monospace is the dominant engineer signal in 2025-2026.
- Data-ink fits the existing project: this repo's recent commits already render a branch graph of public repos. A data-driven header would be a continuation, not a pivot.
- The bento and OS-desktop directions are mainly **layout metaphors for interactive pages**. In a static SVG they reduce to "framed panels" or "a window with a title bar", which can still work as accent framing.

### Gaps
- I could not fetch Webflow's 2026 article (HTTP header overflow), so its full list and example sites are missing. Only the "ASCII art on a design-tool homepage" snippet is cited.
- Fetched gallery pages (minimal.gallery, Awwwards listing pages) carry no style metadata. I could not compute which style dominates gallery features. Godly, Land-book and siteinspire were not fetched.
- Isometric 3D and Japanese-inspired layouts: I found no 2025-2026 sources tying them to developer portfolios. They are omitted as directions rather than invented.
- The live status and current look of named example sites were not checked visually: no screenshots were taken. Only brittanychiang.com's text was fetched.
- No source gives quantitative prevalence for any style.

## Q2. Which languages read as "engineer, serious" vs "designer, playful", and which suit a security/DevOps person?

### Takeaway
Monochrome minimal, dark Linear-style, terminal/ASCII, retro-minimal dither, Swiss grid and data-ink read as engineer-serious. OS-desktop, 3D/immersive, collage/hand-drawn, maximalism, Y2K colour and glass read as designer-playful. For security/DevOps the best fits are a terminal or ANSI log idiom, data-ink status visuals, and dithered or CRT texture on a monochrome base with a single signal accent. That fit is inferred from sources about engineer-coded aesthetics, not from any source about security branding.

### Cited Findings
- Linear's dark Inter look was meant to look "professional to engineers" and is modelled on the dark coding environments engineers prefer — [UX Collective Bootcamp](https://bootcamp.uxdesign.cc/the-rise-of-linear-style-design-origins-trends-and-techniques-4fd96aab7646)
- Monospace "signals technical authenticity". The retro-minimal style is "championed by people who work across Figma and VS Code" and signals "makers who let their work speak for itself" — [UX Tools](https://uxtools.kit.com/posts/rise-of-a-visual-design-trend-retro-minimalism)
- Bruno Simon's 3D site is the archetype of "interactive and playful" developer portfolios — [Elementor](https://elementor.com/blog/best-web-developer-portfolio-examples/)
- Reactions to PostHog's OS site centre on fun and novelty ("fun to drag the windows and icons around") — [Developer-led Substack](https://developerled.substack.com/p/i-went-everywhere-on-posthogs-new); [PostHog](https://posthog.com/blog/why-os)
- Figma frames maximalism, collage (hand-drawn fonts, stickers) and Y2K vibrant palettes as expressive brand trends, with examples from consumer brands (Lush, Starface, Liquid Death, Spotify) — [Figma](https://www.figma.com/resource-library/web-design-trends/)
- The Linear look is now a sameness risk, the "default output of AI design tools" — [buildmvpfast, 2026](https://www.buildmvpfast.com/blog/linear-aesthetic-tokens-density-keyboard-first-ux-2026)
- Hiring audiences favour developer tools because "their target users are the people doing the hiring" — [DEV Community 2026 (snippet)](https://dev.to/_d7eb1c1703182e3ce1782/best-developer-portfolio-examples-2026-2d8m)

### Inferences
- **Engineer-serious:**
  - monochrome minimal
  - Swiss/editorial grid
  - data-ink charts
  - terminal/ANSI, when typeset carefully rather than as a "hacker movie" green-on-black pastiche
  - retro-minimal dither (it reads "crafted engineer" rather than "designer")
  - Linear-style dark glow (serious, but increasingly generic)
- **Middle ground:** bento (organised but template-ish), OS-desktop as a single window frame, generative flow-fields (artful but calm if monochrome), pixel fonts like Departure Mono (nostalgic but technical).
- **Designer-playful:** full OS-desktop, 3D/isometric, collage/hand-drawn, maximalism, Y2K neon, Liquid Glass.
- **Security/DevOps fit, my synthesis:**
  1. Terminal/log idiom: a prompt, a command and structured output such as `nmap`- or `kubectl`-style tables. It is native to the field.
  2. Data-ink "ops" visuals: uptime bars, latency sparklines, a git/branch graph, a status-page row. They signal observability.
  3. Monochrome with one status accent: amber, green or a single "alert" red, used sparingly as in status pages.
  4. Dither or CRT scanline texture, which evokes monitoring screens and surveillance imagery without cliché.
  5. Swiss grid with monospace metadata labels (`ROLE / STACK / LOC`), which reads like a spec sheet.
- **Avoid for security branding:** matrix rain, skulls or hoodies, neon-green-on-black glitch. These are widely seen as cliché, though I found no source that measures this.

### Gaps
- I found no source specifically about visual branding of security or DevOps engineers' personal sites. The fit above is inference.
- No survey covers how recruiters or hiring managers perceive these styles.

## Q3. Which open fonts suit these looks, and can they legally be embedded or subset into an SVG?

### Takeaway
Use OFL-1.1 families: Geist / Geist Mono, JetBrains Mono, Fira Code, Iosevka-based Ioskeley Mono (a Berkeley Mono look-alike), Departure Mono (pixel), Excalifont (hand-drawn), and Inter / IBM Plex / Archivo for Swiss and editorial work. The OFL FAQ explicitly allows embedding a full or subset font in a document. Subsetting for webfont delivery counts as "modification", which triggers renaming only if the font declares a Reserved Font Name. The safest route is a no-RFN font such as Geist, or converting text to outlined paths.

### Cited Findings
- **Geist / Geist Mono:** SIL OFL 1.1, free to "use, modify, and redistribute". CTAN's packaging notes that Geist declares no Reserved Font Name — [Vercel font page](https://vercel.com/font); [geist-font repo](https://github.com/vercel/geist-font); [CTAN](https://ctan.org/pkg/geist-font); [Fontsource](https://fontsource.org/fonts/geist-mono/about)
- **JetBrains Mono** (OFL-1.1) is the free font most often named as the closest to Berkeley Mono, with Fira Code (OFL) and Geist Mono next. These similarity scores are the aggregator's own metric — [FontAlternatives](https://fontalternatives.com/alternatives/berkeley-mono/)
- **Ioskeley Mono** is an Iosevka build configured to imitate Berkeley Mono. It is OFL 1.1 and ships 10 weights and 2 widths — [GitHub ahatem/IoskeleyMono](https://github.com/ahatem/ioskeleymono)
- **Berkeley Mono** is commercial. One guide reports that its licences are "not compatible with open source apps", which I did not verify on the vendor site — [FontAlternatives](https://fontalternatives.com/alternatives/berkeley-mono/)
- **Kode Mono** (width axis 75–125) and M PLUS Code Latin are suggested free fonts with width axes — [FontAlternatives / Made Good Designs](https://madegooddesigns.com/?p=194737)
- **Departure Mono** (pixel monospace): OFL per its release notes and AUR/Anaconda listings. One GitHub metadata index says MIT, so check the repo's LICENSE — [AUR](https://aur.archlinux.org/packages/otf-departure-mono); [newreleases v1.500](https://newreleases.io/project/github/rektdeckard/departure-mono/release/v1.500); [ecosyste.ms](https://awesome.ecosyste.ms/projects/github.com%2Frektdeckard%2Fdeparture-mono)
- **Excalifont** (hand-drawn): OFL-1.1 per Excalidraw, though the same page also mentions an MIT download, so the licence statement is inconsistent. Virgil is OFL-1.1 — [Excalifont](https://plus.excalidraw.com/excalifont); [Virgil](https://github.com/excalidraw/virgil)
- **Inter:** brittanychiang.com sets all text in Inter — [brittanychiang.com](https://brittanychiang.com/). Swiss guides recommend Inter, Archivo and IBM Plex Sans — [Justinmind](https://www.justinmind.com/blog/swiss-style-web-design-everything-you-need-to-know/)
- **readme-typing-svg** takes a Google Fonts `font=` parameter, for example Fira Code — [DEV Community 2026](https://dev.to/flyingsquirrel0419/your-github-profile-readme-is-boring-heres-how-to-fix-it-with-svg-and-github-actions-3pim)
- **OFL FAQ (official):**
  - 1.12: embedding in a document is allowed "in full or as a subset". Modification and redistribution restrictions don't apply because the font "is not intended for use outside the document".
  - 1.13: embedding doesn't change the document's licence, and artwork made with an OFL font isn't subject to the OFL.
  - 1.1: fonts may be used for logos and graphics.
  - 2.6: subsetting a **webfont** for browser delivery "is considered modification" and normally doesn't allow RFNs.
  - 3.1 / 5.9: a Modified Version of a font with RFNs must be renamed internally.
  - 2.10: webfonts are not "embedding".
  - The FAQ does **not** address base64 or data-URI inclusion.

  Source: [OFL FAQ](https://openfontlicense.org/ofl-faq/)
- **Technical:** an SVG rendered as an image cannot use page-level fonts, and GitHub's CSP blocks external font stylesheets. The common workaround is a base64 `@font-face` inside the SVG, which tools such as SVGOMG-Font and svg-embed-font do. No official GitHub doc confirms that Camo preserves data-URI fonts — [Babylon.js forum](https://forum.babylonjs.com/t/uisng-web-fonts-in-an-svg-texture/29407); [Greasy Fork](https://greasyfork.org/en/forum/discussion/comment/27925/); [SVGOMG-Font](https://khawkins98.github.io/svgomg-font/); [svg-embed-font](https://awesome.ecosyste.ms/projects/github.com%2FBTBurke%2Fsvg-embed-font)

### Inferences
- A base64-subset font inside a README SVG sits between "document embedding" (FAQ 1.12, permissive) and "webfont subsetting" (FAQ 2.6, counts as modification). The cautious reading: if the font has an RFN, either rename the subset or outline the glyphs.
- Converting text to `<path>` outlines produces artwork. Under FAQ 1.13 artwork is not subject to the OFL, so this avoids the question entirely, at the cost of selectable text and file size. Keep a text `alt` on the `<img>` for accessibility.
- **Practical pairings:**
  - Terminal/ASCII: JetBrains Mono, Geist Mono or Ioskeley Mono.
  - Retro-minimal/pixel: Departure Mono for display text, with Geist Mono for body text.
  - Swiss/editorial: Inter or Archivo plus IBM Plex Mono for labels.
  - Hand-drawn: Excalifont.
  - Linear-style: Inter or Geist.
- From background knowledge, not verified this session: Inter, IBM Plex and Space Grotesk are OFL. IBM Plex declares the RFN "Plex". Inter, JetBrains Mono and IBM Plex Mono cover Cyrillic. Space Grotesk's Cyrillic coverage is uncertain. Verify each on its repo or Google Fonts page before choosing, especially if Cyrillic text is needed.

### Gaps
- No official GitHub or Camo documentation covers whether `data:` font URIs inside an SVG `<img>` render on github.com. It needs a direct test.
- RFN status of Inter, JetBrains Mono, IBM Plex and Space Grotesk was not verified from their OFL files this session.
- Cyrillic coverage of Geist, Departure Mono and Space Grotesk was not verified. The departuremono.com fetch returned only the title.

## Q4. What motion is tasteful vs distracting, and how is it handled in a README SVG?

### Takeaway
Tasteful 2025-2026 motion is functional, slow and finite: a one-shot typing reveal, a gentle fade or draw-on that settles, or a very low-amplitude ambient drift. Because a README SVG offers no pause control, anything that moves for more than 5 seconds conflicts with WCAG 2.2.2 (Level A). Animations should therefore end on a static frame, or stay sub-threshold and stop under `prefers-reduced-motion`. Browser support for reduced-motion inside an `<img>` SVG is inconsistent.

### Cited Findings
- WCAG 2.2.2 Pause, Stop, Hide (Level A): moving, blinking or scrolling content that "(1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content" needs "a mechanism for the user to pause, stop, or hide it" unless it is essential — [W3C Understanding 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
- 2026 trend writing frames motion as functional micro-interactions that guide users — [Elementor 2026](https://elementor.com/blog/web-design-trends-2026/?utm_id=6608278444742). Figma notes easing should be smooth for luxury brands and snappy for playful ones — [Figma](https://www.figma.com/resource-library/web-design-trends/)
- Glass and blur-heavy effects can slow sites and hurt readability. Overuse is "chaotic and disorienting" — [Rocking Tech](https://rockingtech.co.uk/blog/liquid-glass-web-design-2025); [Squarespace](https://pros.squarespace.com/blog/glassmorphism-design-trend)
- Putting `@media (prefers-reduced-motion: reduce)` rules inside the SVG file is the fix Mozilla used for an animated SVG icon — [Mozilla Bug 1908920](https://bugzilla.mozilla.org/show_bug.cgi?id=1908920)
- A WebKit bug reports that a DevTools reduced-motion override did not reach CSS animations in an SVG embedded in a page, possibly because the SVG is treated as a separate frame. Behaviour is inconsistent — [WebKit Bug 283894](https://bugs.webkit.org/show_bug.cgi?id=283894)
- The CSS Image Animation Module (W3C Working Draft, April 2026) adds an `image-animation` property so host pages can pause animated images, for example under reduced motion. It is a draft, and GitHub would have to adopt it — [W3C WD](https://www.w3.org/TR/2026/WD-css-image-animation-1-20260409/); [explainer](https://drafts.csswg.org/css-image-animation-1/explainer)
- A host-side alternative: a `<picture>` with a `(prefers-reduced-motion: no-preference)` `<source>` serving the animated file and a static fallback — [web.dev](https://web.dev/prefers-reduced-motion); [CSS-Tricks](https://css-tricks.com/?p=289009)
- CSS and SMIL animations both work in README SVGs through Camo; JS does not — [ProfileKit](https://github.com/newtria/ProfileKit)

### Inferences
- **Tasteful for this header:**
  - One-shot typing of 1–3 short lines, finishing in under 5 s. Use `animation-fill-mode: forwards` or SMIL `fill="freeze"`.
  - A cursor blink that stops after a few cycles.
  - A draw-on of a git or branch graph, about 1–2 s.
  - A dither or scanline shimmer at very low contrast, under 5 s or finite.
  - Ease-out curves, 200–800 ms per element, staggered.
- **Distracting:**
  - infinite marquee or scrolling text
  - matrix rain
  - looping glitch, RGB split or flicker (also a photosensitivity risk)
  - fast gradient cycling
  - multiple simultaneous loops
  - anything that shifts layout or keeps moving the text the reader is trying to read
- Use both mechanisms: an in-SVG `@media (prefers-reduced-motion: reduce) { * { animation: none } }`, which jumps to the end state, and a `<picture>` source that serves a static SVG to reduced-motion users. Combine with the dark/light `<picture>` sources: four sources in total, or two if the static file is also the fallback.

### Gaps
- No current (2025-2026) test confirms whether `prefers-reduced-motion` evaluates inside an SVG loaded as `<img>` through GitHub Camo in Chrome, Firefox and Safari. It needs a direct test.
- No source gives a numeric "tasteful duration" standard beyond WCAG's 5-second threshold. The 200–800 ms figures above are conventional practice, not cited.

## Q5 (from the objective). How does each direction translate to an 830–1000 px SVG on GitHub dark/light themes, and how does it degrade at about 375 px mobile?

### Takeaway
Text-, line- and flat-shape-based directions translate best: monochrome minimal, terminal/ASCII, retro dither, Swiss grid, data-ink and flow-field. Blur, glass and 3D directions translate poorly. Make dark and light variants with `<picture>` + `prefers-color-scheme`. Because a 1000-unit-wide SVG shrinks to roughly a third of its size on a phone, display text must be large and dense detail (ASCII, small labels, fine dither) must be coarse or optional.

### Cited Findings
- GitHub supports theme-specific images in Markdown using `<picture>` with `<source media="(prefers-color-scheme: dark|light)">` plus an `<img>` fallback. It was announced in beta in May 2022 and reached general availability in August 2022 **[older, still current]** — [GitHub changelog GA](https://github.blog/changelog/2022-08-15-specify-theme-context-for-images-in-markdown-ga); [GitHub Blog how-to](https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/)
- Other Markdown renderers may not support the `<picture>` pattern — [GitHub Blog how-to (cited concern)](https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/)
- README SVGs go through Camo. CSS and SMIL animation work and JS does not — [ProfileKit](https://github.com/newtria/ProfileKit). External font stylesheets are blocked by CSP — [Greasy Fork](https://greasyfork.org/en/forum/discussion/comment/27925/)
- Glassmorphism depends on CSS `backdrop-filter` over page content — [Rocking Tech](https://rockingtech.co.uk/blog/liquid-glass-web-design-2025)
- Bento grids are hard to make work on mobile and usually collapse to a single column — [DEV Community](https://dev.to/velox-web/how-to-build-a-responsive-bento-grid-with-tailwind-css-no-masonryjs-3f2c)
- PostHog's OS site falls back to a traditional layout on mobile — [PostHog architecture](https://posthog.com/handbook/engineering/posthog-com/technical-architecture)

### Inferences

| Direction | SVG translation (dark/light) | Mobile at ~375 px (scale about 0.34×) |
|---|---|---|
| Monochrome minimal | Excellent. Two flat palettes, one accent. | Good if the name is ≥ 64 units and secondary text ≥ 32 units. |
| Retro-minimal dither | Very good. Pre-render the dither as `<pattern>` or `<rect>` blocks, or as an embedded 1-bit PNG. Light mode needs an inverted dither, not just swapped colours. | Fine dither turns to grey mush. Use coarse cells (≥ 4–6 units) or treat it as background texture. |
| ASCII / ANSI art | Good as `<text>` in an embedded mono font, or as outlined paths. ANSI colours need separate dark and light palettes. | Weak. Character grids below ~5 px are illegible, so keep ASCII decorative and the key text large. |
| Terminal window (prompt + output) | Excellent and native to the field. Typing animation works through Camo. | OK with ≤ 50 columns at ≥ 28–32 units per line. Wide tables break. |
| Linear-style glow | Good on dark (`feGaussianBlur`, radial gradients). Weak on light: glows wash out, so the light variant needs a different treatment. | Good. Gradients scale gracefully. |
| Glass / Liquid Glass | Poor. No `backdrop-filter` over GitHub's page from inside an `<img>`, so it can only blur its own content. Costly filters. | Poor. Low contrast gets worse when small. |
| OS desktop window | Good as a single window with a title bar. A full desktop is too busy. | A single window is OK. Icons and multiple windows become clutter. |
| Bento grid | Fair. Static panels are fine, but SVG can't reflow, so the layout cannot become one column. | Poor. Cells shrink rather than stack. |
| Bold / kinetic typography | Good for oversized static type. Kinetic effects must be finite. | Excellent, because big type survives scaling. |
| Swiss / editorial grid | Excellent. Rules, hairlines, flush-left type and mono labels. | Good if the hairline stroke is ≥ 2 units and labels ≥ 28 units. |
| Neo-brutalism | Good. Thick borders and hard shadows are cheap in SVG. | Good. |
| Generative flow-field | Very good. Generate the paths offline (seeded) and export as `<path>`. Adjust stroke opacity per theme. | Good as texture. Keep path counts moderate for file size. |
| Hand-drawn (Excalidraw) | Good. Rough.js-style paths plus Excalifont. | Fair. Thin wobbly strokes thin out. |
| Pixel / retrofuturism | Good. `shape-rendering="crispEdges"` with a pixel font. | Fair. Pixel fonts need integer-ish scaling to stay crisp. |
| Data-ink (graphs, sparklines, git graph) | Excellent. Regenerate with Actions. | Fair. Axis labels and small marks vanish, so show one or two big numbers. |

- **Size arithmetic:** the README column on a phone is about 343 px (375 minus padding), so a 1000-unit viewBox renders at about 0.34×. A 14-unit label becomes about 5 px (unreadable). 32 units becomes about 11 px, the practical minimum. 64 units becomes about 22 px. For an 830-unit viewBox the scale is about 0.41×.
- **`prefers-color-scheme` inside an SVG** loaded as `<img>` most likely follows the OS or browser scheme, not GitHub's own theme setting (background knowledge, not verified this session). That is why the `<picture>` approach, which GitHub evaluates against its theme, is the reliable switch.
- Plan a third, simplified "mobile-safe" composition: one large name line plus one accent element. Use it as the light/dark design baseline, and treat dense detail (ASCII blocks, chart axes, dither) as progressive decoration that can disappear without harm.

### Gaps
- Whether GitHub's mobile app and mobile web honour `<picture>` theme sources the same way as desktop was not verified.
- Whether GitHub's theme setting, as opposed to the OS setting, drives `prefers-color-scheme` inside an `<img>` SVG was not verified this session.
- Camo's size, time and file limits for large animated SVGs (for example with embedded base64 fonts or a dither PNG) were not found.
