# Standout GitHub profile READMEs: catalog of "hero" concepts and concept families

Research date: 2026-12-08. Methods: the curated lists were fetched; ~45 example profile READMEs were pulled raw with `gh api repos/<u>/<u>/readme` and inspected for how they are built; generator repos were queried for stars and last push; the public widget endpoints were checked with `curl` for HTTP status on 2026-12-08; HN threads were read through the Algolia API.

Legend for the user's requirement (the previous headers were #1, an animated eye or terminal window with a glitch effect, and #2, a git-branch graph of repos coloured by language):
- **[DISTINCT]**: clearly different from both previous headers.
- **[ADJ-#1]**: overlaps with the terminal, CLI or glitch aesthetic of header #1.
- **[ADJ-#2]**: overlaps with header #2's idea of visualising your own GitHub data as a graph.

Privacy note: people are referred to only by GitHub handle.

---

## Which profile READMEs are repeatedly cited in curated lists and articles, and what concept does each use?

### Takeaway
The two biggest curated lists date from 2020. They are organised by technique: Game Mode, GitHub Actions, Dynamic Realtime, Typing, GIFs, Retro, Minimalistic, Just Images, Badges. A small core of profiles recurs as the canonical "creative" ones: timburgan (chess), JonathanGin52 (Connect Four), simonw (self-updating feed), sindresorhus (GIF collage), natemoo-re, jh3y, and the authors of the widget tools. Many list entries have since changed or broken, so the lists are a source of ideas, not proof of what is live in 2026.

### Cited Findings
- abhisheknaiidu/awesome-github-profile-readme groups profiles into these categories: GitHub Actions, Game Mode, Code Mode, Dynamic Realtime, A Little Bit of Everything, Descriptive, Simple but Innovative, Typing Mode, Anime, Minimalistic, GIFs, Just Images, Badges, Fancy Fonts, Icons and Retro. Each category lists GitHub handles. — [awesome-github-profile-readme](https://github.com/abhisheknaiidu/awesome-github-profile-readme)
  - Game Mode lists timburgan, benjaminsampica, DoubleGremlin181, JonathanGin52, rossjrw, kylepls, HFO4 and marcizhu. — [same](https://github.com/abhisheknaiidu/awesome-github-profile-readme)
  - Retro lists BrunnerLivio and fnky. Just Images lists zackkrida, afc163, thewhiteh4t and others. Simple but Innovative lists natemoo-re, jh3y, WaylonWalker, f and others. Minimalistic lists caneco, orhun, lauragift21 and others. GIFs lists saadeghi, sindresorhus, KevCui and others. GitHub Actions lists simonw, sw-yx, thmsgbrt, ouuan, gautamkrishnar and others. — [same](https://github.com/abhisheknaiidu/awesome-github-profile-readme)
  - The list's Tools section now includes 2025–26 additions: an animated pixel-art bonsai grown from commit history (egorthinks/git-bonsai), a contribution graph that falls with physics and collides with text (flycran/github-gravity), contributions drawn as a candlestick chart (starlash7/github-candles), a photo turned into an animated dithered SVG (0xharkirat/dither-portrait), a pixel cat that reacts to CI failures, streaks and releases ("Github Pet"), recently played Spotify tracks rendered through your own Actions (icortesb/vinilo), and a daily "on this day" badge (in-c0/daily-badge). — [same](https://github.com/abhisheknaiidu/awesome-github-profile-readme)
  - The same Tools section still links `visitor-badge.glitch.me`, which returned **HTTP 410 Gone** on 2026-12-08 (see the liveness table under the last question). — [same](https://github.com/abhisheknaiidu/awesome-github-profile-readme); [endpoint](https://visitor-badge.glitch.me/badge?page_id=test)
- coderjojo/creative-profile-readme lists about 290 profiles alphabetically with screenshots. Only four carry notes: saadeghi ("Don't try to play it here!"), sindresorhus (a loading-Octocat GIF), and timburgan and uannabi (both described as too large to fit but too fun not to play). Two entries are marked "profile deleted or username changed". — [creative-profile-readme](https://github.com/coderjojo/creative-profile-readme)
- **The lists have drifted from the live profiles:**
  - sindresorhus's current README is a GeoCities-style collage: a welcome-header GIF, cat-typing and unicorn GIFs, an under-construction GIF, a hit-counter GIF, a row of 88x31-style badges and flames. It is not the loading Octocat the list describes. — [sindresorhus/sindresorhus](https://github.com/sindresorhus/sindresorhus)
  - saadeghi's README is now a single centred daisyUI logo, so the "don't try to play it" fake-game GIF is gone. — [saadeghi/saadeghi](https://github.com/saadeghi/saadeghi)
  - teoxoy (Actions list) and nilfalse (GIFs list) returned no README through the GitHub API on 2026-12-08. — [teoxoy/teoxoy](https://github.com/teoxoy/teoxoy); [nilfalse/nilfalse](https://github.com/nilfalse/nilfalse)
- Stars on profile repos, as a rough measure of admiration (2026-12-08): timburgan/timburgan 1,197 ("Play chess via GitHub"), Andrew6rant/Andrew6rant 1,015, JonathanGin52/JonathanGin52 255, marcizhu/marcizhu 244, rossjrw/rossjrw 203. — [timburgan](https://github.com/timburgan/timburgan); [Andrew6rant](https://github.com/Andrew6rant/Andrew6rant); [JonathanGin52](https://github.com/JonathanGin52/JonathanGin52); [marcizhu](https://github.com/marcizhu/marcizhu); [rossjrw](https://github.com/rossjrw/rossjrw)
- The most-upvoted HN story specifically about profile READMEs is simonw's "Building a self-updating profile README for GitHub" (326 points, 55 comments, July 2020). — [HN 23807881](https://news.ycombinator.com/item?id=23807881); [blog post](https://simonwillison.net/2020/Jul/10/self-updating-profile-readme/)
- A 2023 HN thread on making profiles dynamic with Actions (195 points, 49 comments) brought up more creative profiles in its comments: an emoji fish tank (Krutonium), a README that is also an executable literate-bash script (EgosOwn), and simonw's note that the Actions bot had made about 1,490 commits to his profile. — [HN 35514799](https://news.ycombinator.com/item?id=35514799); [article](https://www.bengreenberg.dev/posts/2023-04-09-github-profile-dynamic-content/)

### Inferences
- The "classic" admired set was fixed in the July 2020 launch wave, when the profile-README feature first appeared. Later standouts (Andrew6rant 2023, seg6 2026) spread through HN and word of mouth rather than through the lists.
- When a list entry is used as an example, its live README should be checked, because roughly one in ten sampled entries had changed concept or broken.

### Gaps
- kautukkundan/Awesome-Profile-README-templates was not fetched, so I can't say which entries it shares with the other two lists.
- Searches surfaced no Reddit (r/github, r/webdev) threads, so community sentiment there is unverified.

---

## What concept families exist? (the catalog)

### Takeaway
About 18 distinct hero families recur. The ones clearly different from the previous two headers are: multiplayer issue/link games; a live shared machine ("GitHub Plays"); the self-updating content feed; the retro Web 1.0 homepage; a single crafted art object; a chat bubble with live data; an emoji or ASCII scene; minimal typography; an executable README; pixel pets; now-playing widgets. Contribution-graph animations and 3D/isometric calendars are further GitHub-data visualisations (adjacent to #2). Neofetch cards, terminal GIFs, man pages and typing SVGs are adjacent to #1.

### Cited Findings

#### 1. Multiplayer games driven by issues or links [DISTINCT]
- **What the visitor sees:** a game board in the README (chess, Connect Four, Royal Game of Ur, tic-tac-toe, a D&D initiative roll) with clickable moves. Clicking a move opens a pre-filled GitHub issue. An Action plays the move, re-renders the board, and updates the leaderboard or game log.
- **How it's built:** issue-title links (for example `issues/new?title=roll|warrior`), a GitHub Action that parses the issue, game state stored in the repo, and board squares as PNG or SVG images in a Markdown table. — [benjaminsampica](https://github.com/benjaminsampica/benjaminsampica)
- **Examples:**
  - timburgan: "Tim's Community Chess Tournament", where anyone plays the next move. Its board is a Markdown table of piece PNGs. Repo still pushed 2026-12-08, 1,197 stars. — [timburgan/timburgan](https://github.com/timburgan/timburgan)
  - JonathanGin52: a community Connect Four game. Shields badges report 20,119 moves played, 1,004 completed games and 2,207 players. — [JonathanGin52/JonathanGin52](https://github.com/JonathanGin52/JonathanGin52)
  - rossjrw: the Royal Game of Ur, team-based and asynchronous. The README showed game #32 in progress, with the board rendered as SVG from a `play` branch. Repo description: "asynchronous and massively-multiplayer — all you need is a Github account". — [rossjrw/rossjrw](https://github.com/rossjrw/rossjrw)
  - marcizhu: an open chess tournament whose board and move list sit between HTML-comment markers that an Action rewrites. — [marcizhu/marcizhu](https://github.com/marcizhu/marcizhu)
  - benjaminsampica: "ROLL FOR INITIATIVE". The visitor picks a class (Warrior, Cleric, Rogue, Wizard) and an issue triggers the roll; the README tallies rolls per class and shows a roll histogram. — [benjaminsampica/benjaminsampica](https://github.com/benjaminsampica/benjaminsampica)
  - kylepls: tic-tac-toe with **no backend at all**. Each square is an in-page anchor link (`#1`…`#9`), and the 138 KB README pre-computes the game tree as anchored sections. — [kylepls/kylepls](https://github.com/kylepls/kylepls)
  - **Dead:** HFO4's "Let's play Pokémon together" streamed an emulator frame from `toy.cloudreve.org`, with buttons as links. The image host did not respond on 2026-12-08. — [HFO4/HFO4](https://github.com/HFO4/HFO4); [endpoint](https://toy.cloudreve.org/image)
- **Admired or criticised:** these are the most-starred profile repos in the lists, and coderjojo's list singles out the chess board as "too fun to not play". — [creative-profile-readme](https://github.com/coderjojo/creative-profile-readme). Unverified risk: the Actions and issue noise is maintenance-heavy. I found no source discussing it.

#### 2. Live shared machine / "GitHub Plays X" [DISTINCT in concept; ADJ-#1 in visuals]
- **What the visitor sees:** a real-time screenshot of a shared terminal. Below it is an on-screen keyboard of linked key images (`esc`, `tab`, `ctrl-c`, a `run-fastfetch` macro). Every visitor types into the same Linux VM.
- **How it's built:** the README embeds PNGs served without caching from the author's VPS (`tty.seg6.space/screen.png`). Each key image links to an endpoint that injects the keystroke and redirects back. Dark and light variants are switched with `<picture>`. — [seg6/seg6](https://github.com/seg6/seg6)
- **Example:** seg6, "Show HN: GitHub Plays Linux" (22 November 2026). The author says an earlier version of the README was a livestream of the workspace, built from screenshots uploaded continuously. — [HN 50595995](https://news.ycombinator.com/item?id=50595995)
- **Note:** this is novel in 2026. It needs a server that is always on and has its own abuse surface. Unlike a fake terminal it is a real one, but it is visually close to header #1.

#### 3. Self-updating content feed ("README as dashboard of my output") [DISTINCT]
- **What the visitor sees:** two or three columns (recent releases, latest blog posts, TILs) that are always current, plus a one-line bio.
- **How it's built:** a cron GitHub Action that scrapes RSS or the GraphQL API and rewrites the content between `<!-- recent_releases starts -->` markers. Layout is an HTML table.
- **Examples:**
  - simonw: three columns (releases, blog, TILs). The README on 2026-12-08 showed releases dated that day. — [simonw/simonw](https://github.com/simonw/simonw); [method write-up](https://simonwillison.net/2020/Jul/10/self-updating-profile-readme/)
  - tw93: "Latest Releases" for his own apps, in a two-column table. — [tw93/tw93](https://github.com/tw93/tw93)
  - rednafi: a centred one-liner plus a "Recent articles" table generated from his blog. — [rednafi/rednafi](https://github.com/rednafi/rednafi)
  - Tooling: gautamkrishnar/blog-post-workflow (3,463 stars) and muesli/markscribe (Go templates; recommended on HN as the easier route). — [blog-post-workflow](https://github.com/gautamkrishnar/blog-post-workflow); [markscribe](https://github.com/muesli/markscribe); [HN 35514799](https://news.ycombinator.com/item?id=35514799)
- **Admired or criticised:** this family has the highest-scoring HN story (326 points). The criticisms are practical: the two-column table looks worse on mobile, and an HN commenter calculated that the cron runs about 78,840 times for about 1,490 commits. — [HN 23807881](https://news.ycombinator.com/item?id=23807881); [HN 35514799](https://news.ycombinator.com/item?id=35514799)

#### 4. Retro Web 1.0 / GeoCities homepage [DISTINCT]
- **What the visitor sees:** a 1990s personal homepage: flame and "welcome" GIFs, an under-construction sign, a hit counter, a guestbook, 88x31 badges, "Best viewed with Internet Explorer".
- **How it's built:** static GIFs committed to the repo. The guestbook is the repo's Issues tab. Counters come from third-party services.
- **Examples:**
  - sindresorhus: welcome-header GIF, cat-typing, unicorn, party Furby, under-construction, counter, a badge row and flames. — [sindresorhus/sindresorhus](https://github.com/sindresorhus/sindresorhus)
  - fnky: fan and fire "welcome" GIFs, a guestbook that links to Issues, a smiley, and an IE badge. Its hit counter `profile-counter.glitch.me` returned **410 Gone**, so the counter is broken. — [fnky/fnky](https://github.com/fnky/fnky); [endpoint](https://profile-counter.glitch.me/fnky/count.svg)
  - BrunnerLivio: a welcome PNG, a handwritten-style SVG note, globe and music GIFs, and a guestbook SVG. — [BrunnerLivio/BrunnerLivio](https://github.com/BrunnerLivio/BrunnerLivio)
- **Admired or criticised:** it works because it is deliberate irony. The same aesthetic is what HN commenters joke about when they mock dynamic profiles (MySpace backgrounds, blink tags, marquees, "under construction"). — [HN 35514799](https://news.ycombinator.com/item?id=35514799). Counters hosted on Glitch died when Glitch ended project hosting (410). — [endpoint](https://visitor-badge.glitch.me/badge?page_id=test)

#### 5. Single crafted art object (one image is the whole hero) [DISTINCT]
- **What the visitor sees:** one striking image and almost nothing else.
- **Examples:**
  - jh3y: the entire README is one linked animated SVG, a spinning gem. — [jh3y/jh3y](https://github.com/jh3y/jh3y)
  - zackkrida: the entire README is one photograph of a building. — [zackkrida/zackkrida](https://github.com/zackkrida/zackkrida)
  - orhun: a spinning Ratatui-logo GIF floated left beside a short bio, with separate dark and light GIFs via `#gh-dark-mode-only` / `#gh-light-mode-only`. — [orhun/orhun](https://github.com/orhun/orhun)
  - guilyx: one 880 px GIF illustrating his robotics work (warehouse robot, drone, formation), then a small row of badges. — [guilyx/guilyx](https://github.com/guilyx/guilyx)
  - Tool: 0xharkirat/dither-portrait (2026) turns a photo into an animated dithered SVG. — [dither-portrait](https://github.com/0xharkirat/dither-portrait)
- **Admired or criticised:** the curated lists file these under "Simple but Innovative" and "Just Images". — [awesome list](https://github.com/abhisheknaiidu/awesome-github-profile-readme)

#### 6. Chat bubble / conversational card with live data (weather, time) [DISTINCT]
- **What the visitor sees:** jasonlong's README is one SVG laid out as chat messages: "Hi, I'm Jason", his city, today's forecast temperature in °F and °C, his job, and his favourite project. — [jasonlong/jasonlong](https://github.com/jasonlong/jasonlong); [chat.svg](https://raw.githubusercontent.com/jasonlong/jasonlong/main/chat.svg)
- thmsgbrt (Actions list): a Mustache-templated README that an Action refreshes with weather ("weather is: …") and Instagram posts. — [thmsgbrt/thmsgbrt](https://github.com/thmsgbrt/thmsgbrt)
- **How it's built:** an SVG regenerated on a schedule with live text inserted. Inference: Actions plus a weather API; I did not inspect the workflow file.

#### 7. Emoji or ASCII scene [DISTINCT]
- Krutonium: the README is an emoji aquarium in a code block, with fish, octopus, whales, a shark and a mermaid over a seabed of shells, crabs and plants. — [Krutonium/Krutonium](https://github.com/Krutonium/Krutonium); mentioned in [HN 35514799](https://news.ycombinator.com/item?id=35514799)
- Andrew6rant's left half is an ASCII-art portrait (see family 13). — [Andrew6rant](https://github.com/Andrew6rant/Andrew6rant)

#### 8. Minimal typographic / text-only [DISTINCT]
- antfu: the whole README is one centred `<samp>` line of dot-separated links (me . blog . projects . talks . podcasts …). — [antfu/antfu](https://github.com/antfu/antfu)
- cassidoo: "Hello, nerds", then a few conversational paragraphs and a plain list of projects. No images. — [cassidoo/cassidoo](https://github.com/cassidoo/cassidoo)
- rednafi: one line ("Roving amateur with a flair for words and wires") plus the articles table. — [rednafi/rednafi](https://github.com/rednafi/rednafi)
- caneco and natemoo-re: a short typographic bio. natemoo-re adds a tagline, a "[ 🩷 Sponsor Me ]" text button, and music widgets that are now broken (family 16). — [caneco](https://github.com/caneco); [natemoo-re](https://github.com/natemoo-re/natemoo-re)
- **Admired or criticised:** widely recommended as the "senior" register (see the next question).

#### 9. Executable / literate README [DISTINCT]
- EgosOwn: the README is a literate bash program. Indented code blocks are valid Markdown and also valid bash; `srcweave --tangle` extracts and runs the scripts, which regenerate and commit the README. — [EgosOwn/EgosOwn](https://github.com/EgosOwn/EgosOwn). An HN commenter praised it as literate programming. — [HN 35514799](https://news.ycombinator.com/item?id=35514799)

#### 10. Pixel pet / living creature / generative growth [DISTINCT in look; mildly ADJ-#2 because it is driven by activity]
- knowprasad/YourTomo (the list's "Github Pet"; the old repo prsdx/github-pet now redirects here): a pixel cat on the profile that reacts to public activity. It is a "zero-dependency Python state machine"; 19 stars, pushed 2026-12-08. — [YourTomo](https://github.com/knowprasad/YourTomo)
- egorthinks/git-bonsai ("Your code grows. So does your tree."): an animated pixel bonsai grown from commit history; 50 stars, pushed 2026-12-06. — [git-bonsai](https://github.com/egorthinks/git-bonsai)
- **Note:** these are 2026 projects with very low adoption, so there are no admired real-world profiles yet.

#### 11. Contribution-graph animations (snake, Pac-Man, Breakout, gravity, candles) [ADJ-#2]
- Platane/snk (6,212 stars, pushed 2026-11-17): a snake eats your contribution grid, rendered as an animated SVG committed to an `output` branch, with dark and light `<picture>` variants. — [Platane/snk](https://github.com/Platane/snk); [Platane profile](https://github.com/Platane/platane)
- abozanona/pacman-contribution-graph (263 stars): an animated SVG in which Pac-Man eats the grid; also has a Breakout mode. — [pacman-contribution-graph](https://github.com/abozanona/pacman-contribution-graph)
- flycran/github-gravity (7 stars) is the physics variant; starlash7/github-candles (2 stars) is the candlestick variant. — [github-gravity](https://github.com/flycran/github-gravity); [github-candles](https://github.com/starlash7/github-candles)
- **Admired or criticised:** the snake has been widely copied since 2020, which makes it close to a default. Inference: it is the same idea as #2 (an animation of your own GitHub data). I found no quantitative source for how overused it is.

#### 12. 3D / isometric contribution calendar or skyline [ADJ-#2]
- yoshi389111/github-profile-3d-contrib (1,811 stars, pushed 2026-12-05): an Action that renders a 3D bar-city of contributions with a language pie, in several themes. The author's own profile ends with it. — [3d-contrib](https://github.com/yoshi389111/github-profile-3d-contrib); [yoshi389111](https://github.com/yoshi389111/yoshi389111)
- lowlighter/metrics (17,516 stars; 47 plugins, 335 options): its `isocalendar` plugin renders an isometric commit calendar. — [metrics](https://github.com/lowlighter/metrics)
- jasonlong/isometric-contributions (3,714 stars) is a browser extension, so the isometric view is not embedded in a README. — [isometric-contributions](https://github.com/jasonlong/isometric-contributions)
- github/gh-skyline (1,387 stars) is a GitHub CLI extension that generates a 3D model (STL) of contribution history. `skyline.github.com` still returns HTTP 200. — [gh-skyline](https://github.com/github/gh-skyline)

#### 13. Neofetch / system-info card [ADJ-#1]
- Andrew6rant: one SVG (separate dark and light files via `<picture>`). On the left is an ASCII portrait; on the right are neofetch-style key/value lines with a `user@host` header, "OS" listing real devices, "Uptime", and auto-computed repos, commits, stars, followers and lines of code. The repo description says an Action calculates those statistics. 1,015 stars; last pushed 2025-03-03. — [Andrew6rant/Andrew6rant](https://github.com/Andrew6rant/Andrew6rant); [dark_mode.svg](https://raw.githubusercontent.com/Andrew6rant/Andrew6rant/main/dark_mode.svg)
- **Admired or criticised:** this is the most-starred non-game profile repo found. It sits squarely in header #1's terminal aesthetic, so it is not a clear alternative.

#### 14. Terminal session, boot GIF, man page, `npx` business card [ADJ-#1]
- x0rzavi/github-readme-terminal (769 stars, last push 2024-11-08): GIFs of a retro PC booting into a *nix terminal. — [github-readme-terminal](https://github.com/x0rzavi/github-readme-terminal)
- manpage.dev (Show HN, January 2026): renders your profile README as a Unix man page. — [HN 46779513](https://news.ycombinator.com/item?id=46779513); [manpage.dev](https://manpage.dev)
- f: the heading is `npx fka` and a footnote says to run it for a terminal version of the intro. This is the "terminal business card" pattern. — [f/f](https://github.com/f/f)
- Generator: readme-SVG/github-profile-readme-generator produces terminal-style retro SVGs. — [readme-SVG generator](https://github.com/readme-SVG/github-profile-readme-generator)

#### 15. Typing SVG and decorative banners [mildly ADJ-#1 for typing; generic]
- DenverCoder1/readme-typing-svg (9,582 stars, pushed 2026-12-07): an SVG that "types and deletes" lines of text. The public endpoint `readme-typing-svg.demolab.com` returned HTTP 200. The list's "Typing.. Mode" category includes matyo91, CyrisXD, mmphego, ABSphreak, MasonSlover and SuperSupeng. — [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg); [awesome list](https://github.com/abhisheknaiidu/awesome-github-profile-readme)
- kyechan99/capsule-render (1,865 stars): wave and gradient header banners; the endpoint returned HTTP 200. — [capsule-render](https://github.com/kyechan99/capsule-render)

#### 16. Now playing / coding-time widgets [DISTINCT, but fragile]
- novatorem: a centred Last.fm/Spotify now-playing card from `novatorem.vercel.app` (HTTP 200 on 2026-12-08), with a "Fork this unlicensed repository" invitation. — [novatorem/novatorem](https://github.com/novatorem/novatorem)
- kittinan/spotify-github-profile (2,294 stars): a hosted Spotify card. — [spotify-github-profile](https://github.com/kittinan/spotify-github-profile)
- natemoo-re: "🎵 Now Playing" and "📈 Top Tracks" tables served from his own `status.nmoo.dev` API, which returned **HTTP 402**, so they are currently broken. — [natemoo-re](https://github.com/natemoo-re/natemoo-re); [endpoint](https://status.nmoo.dev/api/now-playing)
- WakaTime: athul/waka-readme (1,839 stars) and anmol098/waka-readme-stats (4,011 stars). The list owner's own README shows "No activity tracked" in its WakaTime block, a live example of a stale widget. — [waka-readme](https://github.com/athul/waka-readme); [waka-readme-stats](https://github.com/anmol098/waka-readme-stats); [abhisheknaiidu](https://github.com/abhisheknaiidu/abhisheknaiidu)
- A 2026 variant: icortesb/vinilo renders recently played tracks as a static SVG through your own Actions, with no hosted endpoint. — [awesome list Tools](https://github.com/abhisheknaiidu/awesome-github-profile-readme)

#### 17. Stats cards, trophies, streaks, badge walls, visitor counters (the 2020 default) [ADJ-#2; generally the "junior" baseline]
- anuraghazra/github-readme-stats has 79,837 stars. Its README calls the public Vercel instance "best-effort" and unreliable because of rate limits and traffic spikes, and recommends self-hosting. The public endpoint returned **HTTP 503** on 2026-12-08. — [github-readme-stats](https://github.com/anuraghazra/github-readme-stats); [endpoint](https://github-readme-stats.vercel.app/api?username=octocat)
- ryo-ma/github-profile-trophy (6,694 stars): the public endpoint returned **HTTP 504**. Ashutosh00710/github-readme-activity-graph (2,369 stars): the public endpoint returned **HTTP 402**. — [trophy](https://github.com/ryo-ma/github-profile-trophy); [activity-graph](https://github.com/Ashutosh00710/github-readme-activity-graph)
- Badge-wall examples from the lists: thmsgbrt's README has 43 shields.io references; MartinHeinz's has 13 shields badges and 4 github-readme-stats cards under a header image. — [thmsgbrt](https://github.com/thmsgbrt/thmsgbrt); [MartinHeinz](https://github.com/MartinHeinz/MartinHeinz)

#### 18. Templates only, with no verified real profile: newspaper front page, Windows-95 desktop, Web 1.0 guestbook
- GitSkins and profilereadmegenerator.com offer a "Front Page" template that lays a profile out as a newspaper front page. GitSkins also offers a "Web 1.0 Guestbook" template. Windows 95 "retro OS" designs found so far are portfolio *websites*, not README heroes. — [GitSkins templates](https://www.gitskins.com/templates); [profilereadmegenerator](https://profilereadmegenerator.com/); [Windows95-Personal-Profile](https://github.com/Gary-nope/Windows95-Personal-Profile); [wins95Portfolio](https://github.com/Yuteoctober/wins95Portfolio)
- Quote, joke and meme widgets (ABSphreak/readme-jokes, PiyushSuthar/github-readme-quotes, techytushar/random-memer) appear in the Tools list; their endpoints were not checked. — [awesome list Tools](https://github.com/abhisheknaiidu/awesome-github-profile-readme)

### Inferences
- **Concepts clearly different from both previous headers**, ranked by originality and fit for a gallery:
  1. a multiplayer game driven by issues or links (including the anchor-only version, which needs no backend);
  2. a "GitHub Plays" live shared object (any shared canvas, not only a terminal);
  3. a chat-bubble SVG with live weather and time;
  4. the retro GeoCities homepage;
  5. a single crafted art object;
  6. an emoji or ASCII diorama such as the aquarium;
  7. a pixel pet or bonsai that reacts to activity;
  8. the self-updating content feed;
  9. minimal typographic text;
  10. an executable literate README;
  11. newspaper front page or Win95 desktop, where there is no proven real example, so it would be novel.
- Families to *avoid* for differentiation: neofetch cards, terminal boot GIFs, man pages and typing SVGs (too close to #1); snake, Pac-Man and 3D calendars (same idea as #2, a visualisation of your own GitHub data).
- The most durable builds are SVG/PNG files committed to the repo and regenerated by Actions. Every broken example found depended on a live third-party or personal endpoint (Glitch, Vercel free tier, a personal API, an emulator host).

### Gaps
- I found no verified real profiles for map-based heroes (visitor maps or travel maps), the ID-badge/business-card image style, or real newspaper or Win95 README heroes (only templates).
- I did not inspect the workflow files behind jasonlong's chat.svg or thmsgbrt's weather, so the data sources are inferred.
- I could not confirm whether timburgan's and JonathanGin52's games still accept moves end-to-end. Both repos were pushed on 2026-12-08, which suggests they do.

---

## Which approaches are considered tasteful and "senior" vs. cluttered and junior?

### Takeaway
The consistent view, from HN commenters through to 2026 guides, is that one bespoke element tied to your identity or real work, plus genuine content, reads as senior. Stacked generic third-party widgets read as junior or as noise: trophies, streaks, view counters, letter-grade stats cards, walls of tech-logo badges. Reliability is a second argument against them, because broken widget images make a profile look abandoned.

### Cited Findings
- On HN's gh-stats Show HN (November 2026), one commenter called stats cards "Goodhart's law propagation device". Another said the letter grade means nothing to them, and that whether a profile has such a card says more about the developer than its contents. A third said they routinely see followers with elaborate READMEs, few repositories of their own, and thousands of accounts followed. A fourth said commits, stars and PRs used to mean something but are "just noise" now. — [HN 50699285](https://news.ycombinator.com/item?id=50699285)
- In a 2023 HN thread, commenters joked that dynamic profiles only lacked MySpace tiled backgrounds, blink tags, marquees and "under construction" banners. This marks the busy, widget-heavy look as a Web 1.0 throwback rather than professional. — [HN 35514799](https://news.ycombinator.com/item?id=35514799)
- ReadmeDesign (updated November 2026) proposes one test: does an element help a visitor understand your work? It says a technology logo badge does not prove expertise, stats cards are optional and should not replace project explanations, and you should check that the profile still makes sense if an image fails to load. It recommends a short intro, two or three featured projects explained in terms of problem, approach and trade-offs, grouped technologies, and contact links. It cites no data. — [ReadmeDesign](https://readmedesign.com/blog/anti-badge-backlash-github-profile)
- DevBio (30 June 2026) argues the default widget composition has become so common that profiles look identical, so restraint now stands out. Its "40% filler" figure is unsourced. — [DevBio](https://devbio.me/blogs/github-profile-readme-examples-2026)
- Guides summarised by search (SEO or product blogs, low weight) agree that trophy cases, streak counters and "profile views" badges read as filler to hiring managers, recommend at most one to three stats cards, and warn that broken third-party images look neglected. — [unilink 2026](https://app.unilink.us/blog/github-readme-templates-2026); [slategit](https://slategit.com/blog/github-profile-readme-advanced-sections); [gitshine](https://gitshine.com/blog/github-profile-guide)
- Examples of the "senior" register: simonw (pure content, HN's top-rated profile story), antfu (a single `<samp>` link line), cassidoo (plain prose), jasonlong (one SVG), orhun (one logo GIF plus a short bio). — [simonw](https://github.com/simonw/simonw); [antfu](https://github.com/antfu/antfu); [cassidoo](https://github.com/cassidoo/cassidoo); [jasonlong](https://github.com/jasonlong/jasonlong); [orhun](https://github.com/orhun/orhun)
- Copying is a known failure mode. ouuan's README opens with an HTML comment asking people not to copy the whole profile, because copiers have often left his personal information in theirs. — [ouuan/ouuan](https://github.com/ouuan/ouuan)
- Reliability evidence (checked 2026-12-08): github-readme-stats public instance 503, trophy 504, activity graph 402, Glitch counters 410. — see the endpoints cited in family 17 and the liveness table below.

### Inferences
- A clever interactive or artistic hero is admired when it is the *only* gimmick and the rest of the page is real substance (projects, writing). It reads as junior when it is one widget among many.
- For someone moving away from data-visualisation headers, the senior-safe options are: one crafted, self-hosted object (art, chat bubble, game) plus a short typographic bio plus an auto-updated "recent work" list.

### Gaps
- I found no survey or quantitative study of how recruiters or senior engineers perceive these profiles; every source is opinion. Several sources are vendors of README generators and have an obvious bias.

---

## What are newer (2024–2026) trends in profile READMEs, and which services are dead or broken?

### Takeaway
The 2024–26 trends are:
- real interactivity through server-rendered images (GitHub Plays Linux);
- the README turned into other media (man page);
- a move to self-hosted or Actions-generated static assets after the free hosting tiers collapsed (Glitch gone, Vercel quotas);
- small whimsical generators (pixel pets, bonsai, gravity, candlesticks, dither portraits);
- dark/light `<picture>` variants as the norm;
- a minimalist backlash against stat cards, made stronger by scepticism about AI-era activity metrics.

### Cited Findings
- **Live interactive machine:** seg6's GitHub Plays Linux (Show HN, 22 November 2026) uses uncached PNGs and linked key images to drive a shared VM. — [HN 50595995](https://news.ycombinator.com/item?id=50595995); [seg6](https://github.com/seg6/seg6)
- **README as another medium:** manpage.dev (Show HN, January 2026). — [HN 46779513](https://news.ycombinator.com/item?id=46779513)
- **Self-hosting:** gh-stats (Show HN, 30 November 2026) pitches "one self-hostable SVG card", and commenters hit HTTP 502 on its hosted generator. github-readme-stats now recommends self-hosting. vinilo renders Spotify data through your own Actions. — [HN 50699285](https://news.ycombinator.com/item?id=50699285); [github-readme-stats](https://github.com/anuraghazra/github-readme-stats); [awesome list](https://github.com/abhisheknaiidu/awesome-github-profile-readme)
- **The metrics generator is between versions:** lowlighter's profile says he has not been very active on lowlighter/metrics recently and lists the pieces of the next version (mizu.js SVG templating, matcha.css, vercel-deno for easy free self-hosting, astral browser automation). The repo was last pushed 2026-05-29. — [lowlighter/lowlighter](https://github.com/lowlighter/lowlighter); [metrics](https://github.com/lowlighter/metrics)
- **Whimsical micro-generators (2026, low adoption):** YourTomo (19 stars), git-bonsai (50), github-gravity (7), github-candles (2), dither-portrait (4). — [YourTomo](https://github.com/knowprasad/YourTomo); [git-bonsai](https://github.com/egorthinks/git-bonsai); [github-gravity](https://github.com/flycran/github-gravity); [github-candles](https://github.com/starlash7/github-candles); [dither-portrait](https://github.com/0xharkirat/dither-portrait)
- **Dark/light theming as standard:** `<picture>` with `prefers-color-scheme` or the `#gh-dark-mode-only` suffix is used by Platane, Andrew6rant, orhun, seg6, the pacman generator and github-readme-stats docs. — [Platane](https://github.com/Platane/platane); [Andrew6rant](https://github.com/Andrew6rant/Andrew6rant); [orhun](https://github.com/orhun/orhun); [pacman-contribution-graph](https://github.com/abozanona/pacman-contribution-graph)
- **Profile meta-games and AI critique around 2024:** "Praise My GitHub Profile" (215 points, August 2024) and "GitHub Profile Roast" (94 points, August 2024) were LLM tools that comment on a profile. "Rejected GitHub profile achievements" (544 points, July 2023) satirised GitHub's native Achievements badges. — [HN 41154560](https://news.ycombinator.com/item?id=41154560); [HN 41145517](https://news.ycombinator.com/item?id=41145517); [HN 36607439](https://news.ycombinator.com/item?id=36607439)
- **Durable classic generators are still maintained in late 2026:** snk (pushed 2026-11-17), github-profile-3d-contrib (2026-12-05), readme-typing-svg (2026-12-07), blog-post-workflow (2026-11-29). x0rzavi/github-readme-terminal has had no push since 2024-11-08. — [snk](https://github.com/Platane/snk); [3d-contrib](https://github.com/yoshi389111/github-profile-3d-contrib); [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg); [blog-post-workflow](https://github.com/gautamkrishnar/blog-post-workflow); [github-readme-terminal](https://github.com/x0rzavi/github-readme-terminal)

#### Liveness of common widget endpoints (single `curl -L` check, 2026-12-08; one failure can be transient)

| Endpoint | Status | Notes |
|---|---|---|
| [profile-counter.glitch.me](https://profile-counter.glitch.me/fnky/count.svg) | 410 Gone | dead (Glitch); breaks fnky's counter |
| [visitor-badge.glitch.me](https://visitor-badge.glitch.me/badge?page_id=test) | 410 Gone | dead; still listed in the awesome list |
| [toy.cloudreve.org/image](https://toy.cloudreve.org/image) | no response | HFO4's Pokémon game dead |
| [github-readme-stats.vercel.app](https://github-readme-stats.vercel.app/api?username=octocat) | 503 | public instance unreliable per its own README |
| [github-profile-trophy.vercel.app](https://github-profile-trophy.vercel.app/?username=octocat) | 504 | |
| [github-readme-activity-graph.vercel.app](https://github-readme-activity-graph.vercel.app/graph?username=octocat) | 402 | Vercel payment/quota |
| [status.nmoo.dev now-playing](https://status.nmoo.dev/api/now-playing) | 402 | natemoo-re's music widgets broken |
| [readme-typing-svg.demolab.com](https://readme-typing-svg.demolab.com/?lines=hi) | 200 | live |
| [streak-stats.demolab.com](https://streak-stats.demolab.com/?user=octocat) / old herokuapp URL | 200 / 200 | live (the old Heroku URL still resolves) |
| [komarev.com/ghpvc](https://komarev.com/ghpvc/?username=octocat), [visitor-badge.laobi.icu](https://visitor-badge.laobi.icu/badge?page_id=test), [hit.yhype.me](https://hit.yhype.me/github/profile?user_id=1) | 200 | counters live |
| [capsule-render.vercel.app](https://capsule-render.vercel.app/api?type=waving), [novatorem.vercel.app](https://novatorem.vercel.app/api/orchestrator) | 200 | live |

### Inferences
- The broken-widget problem has become the main *practical* argument for taste: a hero that is a committed asset (SVG/GIF/PNG in the repo, regenerated by Actions) survives, and a hero that hot-links a free-tier endpoint eventually rots.
- The freshest frontier is real interactivity through a self-hosted image server: GitHub Plays Linux, and earlier the emulator approach. It is impressive, but it needs infrastructure that is always on and moderated, and the earlier emulator example is already dead.

### Gaps
- I couldn't verify adoption numbers for any 2024–26 trend beyond star counts and HN points.
- I could not determine whether GitHub's own skyline.github.com web generator still produces models. The page loads, and the gh-skyline CLI extension is the maintained path.
