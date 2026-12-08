# Security / networking / DevOps / cloud visual metaphors for a GitHub profile hero image

Scope note for the report writer: the concept catalogue (18 concepts, each with look / borrowed tool language / live data / Python+Actions rendering / gimmick risk) is under Key Question 3 → Inferences, because its main selection criterion is whether the header works as a map of real projects. Tool-UI facts it relies on are in Key Question 1; prior art in Key Question 2; colour and type rules in Key Question 4.

Local context, from the profile repo itself (`/Users/ruslan/terminal-readme`, README.md and git log, read 2026-12-08). The current header is a branch graph of public repos, one branch per language: Python 5, Java 2, TypeScript 1, so 8 repos in total. It is sliced into several `<img>` links so each branch is clickable, uses `<picture>` with media queries for desktop and mobile, and uses `?v=<hash>` cache-busting. Earlier commits show a "terminal header" with a glitch effect that was later dropped. Credly-verified credentials listed: AWS Academy Cloud Foundations and IBM SkillsBuild Cybersecurity Fundamentals. Stated interests: web security, TCP/UDP in Java, Wireshark, nmap, AWS IAM/security groups/VPC, Docker, GitHub Actions, Linux. Any new concept therefore has to work with a small dataset (about 8 repos) and should not simply repeat the terminal-window or branch-graph ideas already tried.

## Key Question 1: What are the distinctive visual languages of tools in this field?

### Takeaway
Each real tool has a precise, documented visual grammar: column sets, state vocabularies, colour semantics and line styles. A header can quote that grammar without copying logos. The most reusable grammars, documented in primary sources, are Wireshark's packet list and coloring rules, nmap's six port states, Zenmap's radial topology encodings, Statuspage's 90-day bars, the GitHub Actions job graph, ATT&CK Navigator's score gradient, AWS diagram conventions and the RFC 9116 security.txt fields.

### Cited Findings

**Wireshark (packet list / details / bytes)**
- The packet list pane shows one line per packet. Default columns are No., Time, Source, Destination, Protocol, Length and Info; the docs also describe a Delta column. The first column carries "related packet" indicators: first or last packet in a conversation, part or not part of the selected conversation, request, response, acknowledgement, duplicate ACK and related segment. Selecting a line fills the "Packet Details" (protocol tree) and "Packet Bytes" (hex) panes. — [Wireshark User's Guide, Packet List pane](https://www.wireshark.org/docs/wsug_html_chunked/ChUsePacketListPaneSection.html)
- Coloring rules are evaluated top to bottom and "the first match wins". Temporary rules (Ctrl+number) last until you quit; permanent rules are saved in a preferences file. — [Wireshark User's Guide 11.3 Packet colorization](https://www.wireshark.org/docs/wsug_html_chunked/ChCustColorizationSection.html)
- Packet coloring rules belong to the configuration profile, not to the UI theme. — [Wireshark User's Guide 11.7 Themes](https://www.wireshark.org/docs/wsug_html_chunked/ChCustThemesSection.html) (from search snippet)
- The current default rule file (`coloring_rules.jsonc`, a JSON format that replaced the old `colorfilters`) gives the exact default palette. Normal rows use dark text `#12272e` on pastel backgrounds: TCP `#e7e6ff` (lavender), UDP `#daeeff` (pale blue), HTTP/HTTP2/HTTP3 `#e4ffc7` (pale green), ARP `#faf0d7`, ICMP `#fce0ff`, SMB `#feffd0`, Routing `#fff3d6`, DCERPC `#c797ff`, TCP SYN/FIN `#a0a0a0` (grey). Error rows invert to a dark `#12272e` background with coloured text: Bad TCP and Checksum Errors in `#f78787`, ICMP errors in `#b7f774`, and HSRP/STP/OSPF state changes in `#fffc9c`. TCP RST, SCTP ABORT and low-TTL rows use a red `#a40000` background with `#fffc9c` or `#ecf0eb` text. Broadcast is `#babdb6` on white. — [wireshark/wireshark `resources/share/wireshark/coloring_rules.jsonc`](https://github.com/wireshark/wireshark/blob/master/resources/share/wireshark/coloring_rules.jsonc) (read via GitHub API, 2026-12-08)

**nmap / Zenmap**
- nmap recognises six port states: open, closed, filtered, unfiltered, open|filtered and closed|filtered. Each has a precise meaning; for example, "filtered" means packet filtering prevents nmap from determining whether the port is open, and closed|filtered is used only by the IP ID idle scan. A bare `nmap <target>` scans 1,000 TCP ports. — [Nmap Reference Guide, Port Scanning Basics](https://nmap.org/book/man-port-scanning-basics.html)
- Zenmap's topology view is a radial graph centred on localhost. Grey concentric rings mark hops, and "each additional ring signifies one more network hop from the center host". — [Nmap book, Zenmap topology](https://nmap.org/book/zenmap-topology.html)
- Zenmap node encodings: circle size grows with the number of open ports. Colour is green for fewer than 3 open ports, yellow for 3–6 and red for more than 6. White marks an intermediate hop that was not scanned. Routers, switches and WAPs are squares; other hosts are circles. Small icons mark router, switch, WAP, firewall, and a padlock for hosts with filtered ports. — [Nmap book, Zenmap topology](https://nmap.org/book/zenmap-topology.html)
- Zenmap edge encodings: primary traceroute links are blue and alternate paths are orange. Line thickness scales with RTT. Hosts without traceroute data hang off localhost on a dashed black line, and unknown hops appear as blue dashed lines with blue-outlined nodes. The view also has "Group children", "Fill region", a fisheye slider and Symmetric vs Weighted layouts. — [Nmap book, Zenmap topology](https://nmap.org/book/zenmap-topology.html)

**Status pages (Atlassian Statuspage "uptime showcase")**
- Turning on uptime showcase adds a 90-day row of daily bars per component, with an uptime % and a full history at `/uptime`. Days with little or no downtime are green or yellow; days with more downtime are orange or red. — [Atlassian Support: Display historical uptime of components](https://support.atlassian.com/statuspage/docs/display-historical-uptime-of-components)
- Uptime is computed from component states, counting minutes in major or partial outage. A competitor (Sorry) deliberately avoids the "traditional uptime bars", which shows the pattern has become a recognisable cliché of the genre. — [Sorry: Uptime vs Atlassian Statuspage](https://www.sorryapp.com/compare/uptime-sorry-vs-statuspage)
- The 90-day window cannot be shortened to 30 days, per an Atlassian community answer. — [Atlassian Community thread](https://community.atlassian.com/t5/Statuspage-questions/Change-number-of-days-Uptime-shown/qaq-p/999783) (via search summary)

**GitHub Actions workflow graph**
- Each workflow run has a real-time visualization graph. Lines between jobs indicate dependencies, and a status icon beside each job shows its state. — [GitHub Docs: Using the visualization graph](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-the-visualization-graph)

**MITRE ATT&CK Navigator**
- Navigator layers colour techniques by score through a gradient defined by a list of colours plus `minValue`/`maxValue`. In layer format v2.2 the default gradient runs red to green over 0–100. Unscored techniques get no gradient colour, and an explicit per-technique colour overrides the score colour. — [ATT&CK Navigator layer format v2.2](https://www.github.com/mitre-attack/attack-navigator/blob/master/layers/LAYERFORMATv2_2.md); [Navigator USAGE.md](https://www.github.com/mitre-attack/attack-navigator/blob/master/USAGE.md)
- MITRE's comparison guide uses one colour per threat group and a blended colour for overlaps, for example yellow, blue and green for shared techniques. — [MITRE: Comparing Layers in Navigator (PDF)](https://attack.mitre.org:443/docs/Comparing_Layers_in_Navigator.pdf) (via search summary)

**AWS architecture diagrams / VPC diagrams**
- AWS-authored diagram conventions say not to modify the colours of official icon libraries, because the colours carry semantic meaning such as service category. Any added colours must come from the AWS brand palette. Solid lines are for primary connections and containers, dashed lines for secondary ones, and lines should be at least 1 pt. Backgrounds should be transparent so diagrams work in light and dark mode. Labels sitting directly on the background use `#7E7E7E`, centred under icons and kept short, with 8 px padding and no visible outer border. — [AWS Networking Best Practices: Conventions (aws.github.io, © Amazon Web Services)](https://aws.github.io/aws-networking-best-practices/community/conventions/)
- Official AWS icon decks list don'ts: do not crop service icons, flip or rotate icons, or change icon shapes, and "all icon sizes are fixed and should not be altered". A 2023 deck states the colours were revised to be accessible on both light and dark backgrounds. — [AWS Architecture Icons deck (SlideShare mirror)](https://www.slideshare.net/slideshow/awsarchitectureiconsdeckforlightbg04282023-2pptx/258567384) (secondary mirror of an AWS deck)
- See Key Question 4 for licensing and release cadence.

**security.txt (RFC 9116)**
- RFC 9116 defines the fields Acknowledgments, Canonical, Contact, Encryption, Expires, Hiring, Policy and Preferred-Languages. Contact and Expires are required, and Expires may appear at most once. The file lives at `/.well-known/security.txt` over HTTPS and is served as `text/plain; charset=utf-8`. Signing it with an OpenPGP cleartext signature is recommended, together with the Canonical field. — [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116)

### Inferences
- Wireshark's default look is not dark mode. It is pastel rows with near-black text, and only error rows invert to dark. A faithful Wireshark-language header on GitHub's dark theme should therefore use the pastel hues as accents (row tints or protocol chips) on a dark surface, or ship a separate light variant. Copying the light pastel table onto a dark README will look pasted-in.
- Wireshark's semantics give a ready, recognisable status vocabulary that is not Matrix-green. Lavender or blue tints work as neutral rows, a red `#a40000` row as the one failure (for example a failed CI run, styled like "TCP RST"), and grey as lifecycle events (SYN/FIN, for example repo created or archived).
- nmap's six states and Zenmap's green/yellow/red-by-count rule are well-defined mappings that can be bound to real repo properties (see Key Question 3). This is better than inventing arbitrary colours.
- The ATT&CK Navigator default red-to-green gradient reads as "bad to good". For a skills heatmap, a single-hue gradient with "unscored = blank" (Navigator's own semantics) avoids implying the person is "red" at something.
- For the items below, the visual grammar was not verified against primary sources in this pass; descriptions in the catalogue are from general domain knowledge and should be checked before imitation: Grafana/Prometheus panels, Kubernetes dashboard, SIEM/SOC consoles, TLS certificate viewers and X.509 field layout, `xxd`/hex dump layout, `dig` and `traceroute` output, tcpdump lines, BGP/"attack maps", threat-model DFDs, CVE/SBOM scanner tables, PGP armor and HTTP header blocks.

### Gaps
- nmap's normal-output page (`nmap.org/book/output-formats-normal.html`) returned 404. The exact header and footer strings ("Starting Nmap …", "Nmap scan report for …", "Host is up (…s latency)", "PORT STATE SERVICE VERSION", "Nmap done: …") are therefore from general knowledge, not verified here.
- No primary-source screenshots or specs were collected for Grafana panel types, the Kubernetes Dashboard, SIEM UIs (Splunk, Elastic, Sentinel), certificate viewers (browser or OS), dig, traceroute, tcpdump, Threat Dragon or Microsoft Threat Modeling Tool DFD stencils, Trivy or Grype output, or OpenPGP armor (RFC 4880/9580).
- I did not check whether Wireshark's name and fin logo, Grafana's logo, or GitHub's Octicons carry specific trademark or licence terms (Octicons are believed MIT-licensed, but that was not verified here).

## Key Question 2: Which of these have already been used in GitHub profile READMEs or developer portfolio sites?

### Takeaway
Terminal-window and typing-text headers are saturated: tools exist for scripted terminal GIFs and typing SVGs, a mock `nmap` typing header was seen, and the user's own profile already did a terminal header. Status-page output (Upptime) and isometric contribution charts (lowlighter/metrics) are also established. In this limited search I found no examples of Wireshark-packet-list, Zenmap-topology, VPC-diagram, Actions-graph, ATT&CK-style or certificate-viewer profile headers. That suggests room to differentiate, but the absence is not proven.

### Cited Findings
- **Terminal GIF generator:** `x0rzavi/github-readme-terminal` generates "minimalistic retro terminal GIFs" for profile READMEs and needs Python 3.9+ and FFmpeg. — [github.com/x0rzavi/github-readme-terminal](https://github.com/x0rzavi/github-readme-terminal)
- **Typing-text SVG:** README Typing SVG (DenverCoder1) creates animated typing text for profile READMEs. — [best-of-web listing of readme-typing-svg](https://best-of-web.builder.io/library/DenverCoder1/readme-typing-svg)
- **Mock nmap header:** a GitLab profile README uses a typing SVG with a hand-written mock `nmap --open -p social` scan. It is not live data. — [gitlab.com/TranMinhCuong-Tech](https://gitlab.com/TranMinhCuong-Tech) (seen only via search snippet; content not verified directly)
- **Terminal card from GitHub data:** a "terminal card generator" fetches GitHub data and simulates terminal commands and outputs. — [Peerlist: terminal card generator](https://peerlist.io/hritik1/project/terminal-card-generator--github-profiles)
- **Isometric commit calendar:** lowlighter/metrics' isocalendar plugin is driven by GitHub GraphQL contribution data and renders one isometric block per day, with height equal to that day's contributions, plus streak and average stats. It runs as a GitHub Action producing SVG. — [lowlighter/metrics isocalendar README](https://www.github.com/lowlighter/metrics/blob/v3.32/source/plugins/isocalendar/README.md); [DEV: Rendering the commit calendar in isometric view](https://dev.to/lowlighter/rendering-the-commit-calendar-in-isometric-view-2ccg)
- **Status page on GitHub:** Upptime is an "open-source uptime monitor and status page, powered entirely by GitHub Actions, Issues, and Pages". Scheduled workflows check endpoints (as often as every 5 minutes), open an Issue when a site is down and close it on recovery, auto-generate a README status/uptime table, and commit shields.io endpoint JSON for badges. — [github.com/upptime/upptime](https://github.com/upptime/upptime)
- A README using Upptime shows a title like "Live Status: 🟩 All systems operational". — [github.com/mikesprague/skydark-status](https://github.com/mikesprague/skydark-status)
- **Typical security-student profile READMEs** follow the standard badge/stats template: role line ("Jr. Pentester | CTF Player | Red Team"), certifications, tools lists (Burp Suite, Metasploit, Wireshark), GitHub stats cards, top-languages widget, streak counter, and a snake-animated contribution graph. — [awesome.ecosyste.ms: WildZarek](https://awesome.ecosyste.ms/projects/github.com%2Fwildzarek%2Fwildzarek); [awesome.ecosyste.ms: RadeelAhmad](https://awesome.ecosyste.ms/projects/github.com%2Fradeelahmad%2Fradeelahmad); [awesome.ecosyste.ms: HackfutSec](https://awesome.ecosyste.ms/projects/github.com%2Fhackfutsec%2Fhackfutsec); [github.com/muhammd](https://github.com/muhammd) (all via search snippets)
- **Terminal-style portfolio sites (not READMEs):**
  - TermFolio: a JSON-configured browser terminal. — [awesome.ecosyste.ms: terminalfolio](https://awesome.ecosyste.ms/projects/github.com%2Fk0msenapati%2Fterminalfolio)
  - A Linux-desktop/zsh-prompt portfolio with a security section. — [salmansyuhada.github.io](https://salmansyuhada.github.io/)
  - A Kali-Linux-themed portfolio. — [Devpost](https://devpost.com/software/madhav-shah-s-kali-linux-portfolio)
  - "Cyber Portfolio — Terminal UI", a commercial template marketed with a "realistic hacker UI". — [Product Hunt](https://www.producthunt.com/p/cyber-portfolio-terminal-ui)
  - A portfolio served over SSH built with Go and charmbracelet/wish. — [Medium: terminal-based SSH portfolio](https://kaustubhpatange.medium.com/standing-out-with-terminal-based-ssh-portfolio-aa7b6a2eb1ad)
  - freeCodeCamp tutorials on building terminal portfolios. — [freeCodeCamp](https://www.freecodecamp.org/news/how-to-create-an-interactive-terminal-portfolio-website/)

### Inferences
- "Terminal window with typed command" is the default security-portfolio look. It is template-ised (free tools plus paid templates), so on its own it no longer signals expertise. The user has already shipped and moved away from it.
- An nmap-style header is only distinctive if its rows are real data. The prior art found is a hand-written mock.
- Upptime shows that "status page powered by Actions" is a credible, real-data DevOps pattern. A header that borrows status-page grammar for real CI/Pages health is in the same honest spirit, rather than the decorative spirit of matrix rain or snakes.
- Tool-UI metaphors beyond "terminal" (packet capture, radial topology, VPC diagram, Actions job graph, cert viewer, security.txt) appear unclaimed in the profile-README space, based on this limited search.

### Gaps
- The GitHub-wide search was not exhaustive. GitHub's own code search (which needs login) for terms like "Nmap scan report" or "security.txt" in `*/README.md` of user-named repos, and Dribbble/Behance "security engineer portfolio" shots, were not reviewed. I can't claim no Wireshark/VPC/Actions-graph headers exist.
- I could not view the HackfutSec, WildZarek and similar READMEs directly; their contents come from index snippets.

## Key Question 3: Which concepts double as a "map" of the person's projects?

### Takeaway
The strongest concepts bind a tool's existing state vocabulary to real GitHub data:
- repos as hosts in an nmap report or a Zenmap radial (the natural evolution of the current branch graph),
- repos as services placed in public and private subnets of a VPC diagram,
- repos' latest workflow runs as an Actions job graph or status-page rows,
- recent events as packet-list rows.

All of these are feasible with the GitHub REST API from a Python cron job. For the purely textual metaphors (security.txt, HTTP headers, cert viewer), live data shrinks to timestamps, SHAs and badge dates.

### Cited Findings
- **Repo languages:** `GET /repos/{owner}/{repo}/languages` returns bytes per language. It was verified live on a public repo: `{"Markdown":18726,"JSON":5371,"YAML":2113}` for upptime/upptime (via `gh api`, 2026-12-08). — [GitHub REST: repos](https://docs.github.com/en/rest/repos/repos)
- **Workflow runs:**
  - `GET /repos/{owner}/{repo}/actions/runs` takes the filters `status`, `branch`, `event`, `created` (date range) and `per_page` (max 100).
  - Each run has `status`, `conclusion`, `run_started_at`, `updated_at`, `name`, `head_branch`, `run_attempt` and `html_url`.
  - Status filter values include completed, success, failure, cancelled, skipped, timed_out, in_progress, queued and waiting.
  - Source: [GitHub REST: Workflow runs](https://docs.github.com/en/rest/actions/workflow-runs).
  - Verified live: upptime/upptime's latest run returned `{"name":"Updates CI","event":"schedule","status":"completed","conclusion":"success","run_started_at":"2026-12-08T14:07:58Z","updated_at":"2026-12-08T14:08:12Z","run_attempt":1}`, with `total_count` 6500.
- **Public events:** `GET /users/{user}/events/public` returns typed events (for example `PushEvent`) with `created_at`. Verified live against a public account via `gh api`.
- **Contribution calendar:** GraphQL contribution data feeds per-day calendars, as lowlighter/metrics does. — [lowlighter/metrics isocalendar](https://www.github.com/lowlighter/metrics/blob/v3.32/source/plugins/isocalendar/README.md)
- **Status-like JSON in the repo:** Upptime shows the pattern of a cron workflow committing generated JSON and README tables to the repo, with shields.io endpoint badges reading that JSON. — [upptime/upptime](https://github.com/upptime/upptime)
- **Credly:** the documented Credly API is an authenticated organisation/issuer API (for example `/organizations/{id}/badges.json` with `filter=user_id::…` and an Authorization header). Credly says users control what is public about themselves. — [Credly getting started](https://www.credly.com/docs/getting_started); [Credly web service API](https://credly.com/docs/web_service_api)
- Zenmap's encodings (ring = hop, size and colour = open-port count, square vs circle = device type, edge thickness = RTT, dashed = unknown) are documented and map directly onto graph data. — [Nmap book, Zenmap topology](https://nmap.org/book/zenmap-topology.html)
- AWS diagram grammar of solid containers vs dashed secondary containers, transparent background and grey labels. — [AWS Networking Best Practices: Conventions](https://aws.github.io/aws-networking-best-practices/community/conventions/)

### Inferences

#### Concept catalogue (18 concepts)

Common rendering stack for all concepts:
- **Data:** a Python script in a scheduled GitHub Actions workflow calls the REST/GraphQL API with `GITHUB_TOKEN` (or `gh api`), then writes SVG via string templates or `svgwrite`.
- **Output and caching:** it commits only when the SVG content hash changes, and the README references the file with `?v=<hash>`, as the repo already does.
- **Animation:** CSS `@keyframes` or SMIL only, since JS is stripped (see Key Question 4).
- **Responsive and theme:** desktop/mobile and light/dark variants via `<picture>` (already used in the repo for desktop vs mobile).
- **Clickability:** the existing "slice the header into several `<img>` links" technique can make individual hosts, rows or nodes clickable.

Risk scale below: **Low** means reads as professional tooling with real data. **High** means likely to read as costume or "Hollywood hacker".

**1. Zenmap radial topology of repos (best map; natural successor to the current branch graph)**
- *Looks:* a centre node (the profile, "localhost") inside grey concentric rings. Ring 1 holds language "routers" drawn as squares; ring 2 holds repos as circles. Circle size encodes commits or stars, and circle colour is green/yellow/red by a count, as in Zenmap. Edges are blue and their thickness encodes "RTT" (days since last push). Repos with no CI hang off a dashed line, and a padlock glyph marks repos with security tooling (for example a CodeQL or Dependabot config present).
- *Borrows:* Zenmap topology semantics (sourced above). Use plain geometric shapes; no nmap "eye" logo.
- *Data:* `/users/{u}/repos` (language, pushed_at, stargazers_count, archived, topics), `/languages`, and the contents API to detect `.github/workflows` or `dependabot.yml`.
- *Render:* compute polar coordinates in Python, emit static SVG, and optionally add a slow SMIL `animateMotion` "probe" dot travelling along one edge per cycle.
- *Gimmick risk:* Low. It is a genuine map and degrades gracefully with 8 repos. The risk is that it looks too close to the current branch graph.

**2. nmap scan report where each repo is a host**
- *Looks:* a terminal block containing `Nmap scan report for <repo>`, `Host is up (<n>d latency)` (days since last push), and a port table. The "ports" are the repo's real stack (for example `443/tcp open https  pages` if GitHub Pages is on, or `—/ci open actions  <last conclusion>`). The footer reads `Nmap done: 8 IP addresses (7 hosts up)`, where "down" means archived.
- *Borrows:* nmap normal-output layout, plus the six documented port states as a vocabulary: open = active, filtered = private or archived, closed = no activity in 90 days.
- *Data:* repos plus Pages (`has_pages`) and runs.
- *Render:* monospace `<text>` with rows revealed by staggered CSS opacity keyframes; no fake typing of the command needed.
- *Gimmick risk:* Medium-High. Mock nmap headers already exist (Key Question 2). It is only defensible if every row is real, so use no fake IPs.

**3. Wireshark-style packet list of recent activity (with details/bytes pane)**
- *Looks:* a packet list with columns No. / Time (relative seconds since the window start) / Source (repo) / Destination (branch or `pages`) / Protocol (event type, e.g. PUSH, CI, RELEASE) / Length (commits or files changed) / Info (first line of the commit message or the run name).
- *Row colours:* Wireshark's default semantics, adapted to dark. Neutral pushes take TCP lavender, successful runs take HTTP pale green, a failed run takes the RST red `#a40000` row with `#fffc9c` text, and repo created or archived takes SYN/FIN grey.
- *Details pane:* the selected (latest) row expands below as a protocol tree (Frame → Repo → Workflow → Job), plus a short hex/ASCII bytes strip of the commit SHA or message.
- *Borrows:* the Wireshark packet list, coloring rules and three-pane layout (sourced above). Use no fin logo or Wireshark name in the image.
- *Data:* `/users/{u}/events/public` and `/actions/runs`.
- *Render:* table SVG; rows "arrive" with a staggered fade, and a "capturing…" dot pulses.
- *Gimmick risk:* Medium. It is highly relevant to the stated Wireshark/TCP coursework and uses real data. The risk is density: 7 columns are unreadable on mobile, so ship a 3-column mobile variant.

**4. VPC diagram where repos are services in subnets**
- *Looks:* nested rounded containers, Region → VPC → two "AZ" columns → public and private subnets. Repos with a live URL (Pages or homepage) sit in the public subnet behind an "internet gateway" node that links to the site. Coursework, CLI and library repos sit in the private subnet. A dashed "security group" boundary wraps repos sharing a language. One "NAT"-like edge shows CI reaching out.
- *Borrows:* AWS diagram conventions: solid primary containers, dashed secondary, transparent background, `#7E7E7E` labels. Draw neutral custom glyphs instead of official icons (see Key Question 4 licensing).
- *Data:* repos (`has_pages`, `homepage`, language, topics).
- *Render:* a static grid layout in Python; an optional slow dashed "flow" animation on edges (`stroke-dashoffset` keyframes).
- *Gimmick risk:* Low-Medium. It signals AWS IAM/SG/VPC literacy directly. The risk is looking like a homework diagram if over-labelled, and AWS icon usage is a licensing grey area.

**5. GitHub Actions job graph where each repo is a job**
- *Looks:* rounded job boxes with status glyphs (check, cross, spinner, skipped) and connector lines, exactly like the run visualization graph. Each box is one repo's latest workflow run (name, duration, relative time). A final "deploy" job represents the profile header workflow itself.
- *Borrows:* the GitHub Actions visualization graph (dependency lines plus a status icon per job, sourced above). Draw your own glyphs.
- *Data:* `/repos/{o}/{r}/actions/runs?per_page=1` per repo (status, conclusion, run_started_at, updated_at).
- *Render:* SVG boxes plus Bezier connectors; CSS-rotating spinner for `in_progress`; marching-ants edge animation.
- *Gimmick risk:* Low. It is literal DevOps with real data. It may look sparse if few repos have CI, but that is itself an honest nudge to add CI.

**6. Status page with 90-day bars per repo or system**
- *Looks:* an "All systems operational" banner, then one row per component (Pages site, CI across repos, each active repo) with 90 thin daily bars and a % figure.
- *Borrows:* Statuspage uptime showcase colours (green, yellow, orange, red), sourced above.
- *Data, two honest options:*
  - (a) real HTTP uptime of the GitHub Pages site, checked by the cron job and stored as JSON in the repo, Upptime-style;
  - (b) per-day CI pass ratio from runs filtered by `created`, labelled "CI health", not "uptime".
- *Render:* `<rect>` bars; an optional pulse on the status dot.
- *Gimmick risk:* Low-Medium. It is credible, but the bars pattern is so common that a competitor deliberately avoids it. Do not call it "uptime" if it is commit activity.

**7. Grafana/Prometheus-style dashboard row**
- *Looks:* 4–5 dark panels: a stat panel (repos, stars), a time series (commits per day, 30 days), a gauge (CI success %), a bar gauge (language bytes), with PromQL-like titles such as `sum(rate(commits[7d]))`.
- *Borrows:* Grafana panel grammar (unverified here).
- *Data:* GraphQL contributions, `/languages`, runs.
- *Render:* sparklines and arcs in SVG.
- *Gimmick risk:* Low for professionalism, but it converges with generic "GitHub stats cards" and is less distinctive.

**8. ATT&CK-Navigator-style coverage matrix of skills**
- *Looks:* a dense grid. Columns are domains (Recon/Networking, Web, Identity/IAM, Network controls, Containers, CI/CD, Linux, Crypto); cells are concrete skills shaded by evidence score, with unscored cells left blank (Navigator semantics).
- *Borrows:* the Navigator heatmap (sourced above), but not ATT&CK's actual tactic/technique content or name (see Key Question 4).
- *Data:* evidence counts from repo topics or a mapping file plus Credly credentials; for example, a cell lights up when a repo tagged `wireshark` exists.
- *Render:* a static grid; an optional row-by-row fill-in animation.
- *Gimmick risk:* Medium-High. Self-scored heatmaps resemble the skill-bar anti-pattern. A red-to-green gradient implies weakness. It works only if every lit cell links to evidence.

**9. TLS certificate viewer / X.509 card**
- *Looks:* a cert-viewer panel:
  - Subject (CN = handle, O = university, L = Warsaw);
  - Issuer chain (credential issuers such as AWS Academy and IBM SkillsBuild, verified via Credly);
  - Validity Not Before/After (credential issue/expiry or study period);
  - Subject Alternative Names (site, LinkedIn);
  - "Key Usage" (focus areas);
  - SHA-256 fingerprint, which is the real hash of the current README.
- *Borrows:* browser and OS certificate viewers and RFC 5280 field names (not verified here).
- *Data:* Credly (public-badge JSON availability unverified, see Gaps; fall back to a hand-maintained YAML), the README hash, and the last commit date.
- *Render:* static; an optional "chain verified ✓" draw-in.
- *Gimmick risk:* Medium. It is clever and on-theme for TLS and web security, but text-heavy, and as a hero it says little about projects.

**10. HTTP request/response exchange**
- *Looks:* two monospace blocks. On the left, `GET /about HTTP/1.1` with a Host line. On the right, `HTTP/2 200` and real-looking security headers:
  - `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options`;
  - `Last-Modified:` (real last-commit date);
  - `ETag: "<short sha>"`;
  - `Server-Timing: ci;dur=<last run ms>`;
  - a restrained `X-Focus: DevSecOps`.
- *Borrows:* HTTP/1.1 and HTTP/2 header blocks as seen in DevTools or curl (not verified here).
- *Data:* last commit, SHA, run duration.
- *Render:* static or a line-by-line reveal.
- *Gimmick risk:* Medium. It signals web security well, but jokey headers (for example `X-Coffee-Level`) quickly become cringe. It is better as a secondary block than the hero.

**11. security.txt contact card (RFC 9116)**
- *Looks:* the literal file shown as text:
  - `Contact:` (LinkedIn/Telegram);
  - `Expires:` (a real date, regenerated by cron; this field is required);
  - `Preferred-Languages: en, pl, de, ru, uk`;
  - `Canonical:`;
  - `Policy:`;
  - optionally a real OpenPGP cleartext signature block around it.
- *Borrows:* RFC 9116 (sourced above).
- *Data:* the generation date and links; mostly static.
- *Render:* static text.
- *Gimmick risk:* Low. It is understated and accurate, a good footer or contact block rather than a hero. The `Hiring:` field means "the org is hiring", so do not repurpose it for "I'm looking for an internship".

**12. dig DNS answer for the profile domain**
- *Looks:* a `dig` layout with QUESTION SECTION, ANSWER SECTION, `;; Query time:` and `;; WHEN:`, showing real A, AAAA and CNAME records of the GitHub Pages domain resolved in the runner. TXT records carry the one-line bio.
- *Borrows:* dig output (unverified here).
- *Data:* a real DNS lookup (for example with `dnspython`) and the generation timestamp.
- *Render:* static text.
- *Gimmick risk:* Medium. It has authentic networking data, but low information about projects.

**13. traceroute that doubles as a timeline**
- *Looks:* numbered hops. Each hop is a repo in creation order (hostname = repo, "RTT" columns = commits / days active / stars), and the last hop is "current focus". A `* * *` hop marks a gap.
- *Borrows:* traceroute output (unverified here).
- *Data:* `created_at` and `pushed_at` per repo.
- *Render:* rows appearing in sequence via CSS delay.
- *Gimmick risk:* Medium. The path metaphor is coherent, but `* * *` jokes and fake latencies can feel forced.

**14. OSI / TCP-IP stack with encapsulation**
- *Looks:* 4 or 7 stacked layer bars. Each layer lists the repos and skills operating there: L7 web-security and HTTP projects, L4 Java TCP/UDP socket programs, L3 VPC/security groups, Docker/Linux as the host. An animated "packet" descends, gaining headers.
- *Borrows:* the textbook OSI model and Wireshark's protocol-tree order (Frame → Ethernet → IP → TCP → HTTP).
- *Data:* repo topics mapped in a config file, plus language bytes for bar widths.
- *Render:* stacked rects; SMIL translate for the packet.
- *Gimmick risk:* Medium. It is clear, but classroom-flavoured.

**15. Hex dump / packet-bytes hero**
- *Looks:* an `xxd`-style block (offset | 16 hex bytes | ASCII) where the ASCII column spells the bio. Byte ranges are highlighted in field colours, as Wireshark highlights bytes for a selected field, with a small legend mapping ranges to "fields" (name, focus, location).
- *Borrows:* the packet bytes pane.
- *Data:* the bytes of the README or bio and the latest commit SHA.
- *Render:* static; an optional highlight sweep.
- *Gimmick risk:* High. It is pretty but low-information, and close to "hex rain" aesthetics.

**16. docker ps / kubectl get pods table**
- *Looks:* `CONTAINER ID` (short SHA), `IMAGE` (repo:language), `STATUS` (`Up 3 days` = since last push, `Exited (1)` = last CI failed), `PORTS`, `NAMES`.
- *Borrows:* Docker and kubectl CLI tables (unverified here).
- *Data:* repos plus runs.
- *Render:* a text table with a blinking cursor at most.
- *Gimmick risk:* Medium. It is legible and relevant to Docker, but structurally the same as the nmap table.

**17. Threat-model DFD of the profile pipeline itself (meta, DevSecOps)**
- *Looks:* a data-flow diagram of how the header is built: external entity "Visitor" → GitHub CDN/camo → repo `assets/` data store ← process "Actions cron: generate.py" ← GitHub API. Dashed trust boundaries separate the runner, GitHub and the public internet. Tiny STRIDE letters annotate edges, and a live badge shows the last run's status and time.
- *Borrows:* threat-modeling DFD notation (not verified here).
- *Data:* the profile workflow's own runs.
- *Render:* static boxes and arrows; dashed boundaries.
- *Gimmick risk:* Low-Medium. It is very literate for security reviewers but abstract for non-specialists, so it works better as a secondary "how this header works" diagram.

**18. World "attack map" / live threat arcs (anti-recommendation)**
- *Looks:* a dark world map with glowing arcs.
- *Borrows:* vendor threat-map marketing.
- *Data:* none that is real and safe. Stargazer locations would mean geocoding free-text user locations, which is a privacy concern.
- *Gimmick risk:* Very High. It is the canonical "Hollywood" look (Key Question 4). Listed only so the report can explicitly reject it.

#### Ranking by "carries real information"
- **Map-grade:** 1 (Zenmap radial), 4 (VPC), 5 (Actions graph), 3 (packet list), 6 (status bars), 2 (nmap).
- **Partial:** 7, 8, 13, 14, 16.
- **Identity only:** 9, 10, 11, 12, 17.
- **Decorative:** 15, 18.

With only about 8 repos, row-per-repo concepts (2, 5, 16) and ring layouts (1) fit naturally. 90-day bars (6) and calendars need enough activity to avoid looking empty.

#### Hybrid suggestions
- A Zenmap-style radial (1) whose node colours follow Actions conclusions (5) keeps the current graph's clickability while adding real state.
- A compact packet list (3) can serve as the "activity" strip under a quieter identity block (11 or 9).

### Gaps
- Whether a Credly user's public badges can be fetched without authentication (for example a per-user `badges.json`) was not confirmed. The documented API is authenticated and issuer-side, so treat Credly-driven fields as "manually maintained, linked to verify" unless tested.
- I did not verify whether GitHub-hosted runners permit ICMP or `traceroute` to external hosts. For concepts 12 and 13, only a DNS lookup is assumed safe.
- I did not verify a GitHub endpoint for SBOM or Dependabot alerts on public repos. A CVE/SBOM-table concept was therefore left out of the catalogue. It is possible via OSV.dev or a dependency-graph SBOM export, but unverified.

## Key Question 4: Typography and colour conventions that read as professional rather than "Hollywood hacker"

### Takeaway
Professional tools treat colour as status semantics, never as ambience:
- Wireshark: pastel rows, red only for resets and errors.
- Zenmap and Statuspage: green/yellow/red only for counts and outages.
- Carbon: colour always paired with shape and label.
- AWS: transparent background, grey labels, unmodified category colours.

The "hacker" cliché is green-on-black scrolling text with no meaning. Use a neutral dark (or transparent) surface, one restrained accent, monospace for data only, and real, legible values. Licensing: AWS icons are granted for architecture diagrams and must not be modified; ATT&CK content needs MITRE's notice, and the names are trademarks. Safer to imitate grammar with your own glyphs.

### Cited Findings
- **Hollywood clichés:**
  - The Matrix-style scrolling green characters carry no meaning and are used to baffle the audience; Intego calls them essentially a screensaver. Real command-line output is far smaller and utilitarian, showing a query's result. — [Tufts COMP116 paper on cinematic hacking (PDF)](https://www.cs.tufts.edu/comp/116/archive/fall2016/mbelkin.pdf); [Intego: How computer security is depicted in movies and TV](https://www.intego.com/mac-security-blog/how-computer-security-is-depicted-in-movies-and-tv/)
  - Listed clichés include "upwards of five monitors (half of which display incomprehensible green text on a black screen)". — [Rasmussen: Hollywood hacking](https://www.rasmussen.edu/degrees/technology/blog/hollywood-hacking/)
  - Flashy pop-ups and green-on-black screens are film shorthand for hacking. — [Authentic8: Hollywood hacks and hackers](https://www.authentic8.com/blog/hollywood-hacks-and-hackers)
- **Colour plus shape plus label:** Carbon's status indicators pair a shape, an icon, a meaningful colour and a descriptive label. Carbon targets WCAG AA: 4.5:1 for text, 3:1 for large text and UI components. — [Carbon: Status indicator pattern](https://www.carbondesignsystem.com/patterns/status-indicator-pattern); [Carbon: Accessibility – color](https://carbondesignsystem.com/guidelines/accessibility/color)
- Dynatrace's health patterns say not to rely on colour alone and to add labels to icon-only or shape-only indicators. — [Dynatrace: Status and health](https://developer.dynatrace.com/design/patterns/status-and-health/)
- **Pro-tool colour semantics:**
  - Wireshark default rows are pastel with `#12272e` text; red `#a40000` is reserved for RST/ABORT/TTL problems. — [Wireshark coloring_rules.jsonc](https://github.com/wireshark/wireshark/blob/master/resources/share/wireshark/coloring_rules.jsonc)
  - Zenmap uses green/yellow/red only for open-port count bins, plus blue and orange for paths. — [Nmap book, Zenmap topology](https://nmap.org/book/zenmap-topology.html)
  - Statuspage uses green/yellow → orange/red only for downtime severity. — [Atlassian Support](https://support.atlassian.com/statuspage/docs/display-historical-uptime-of-components)
- **AWS diagrams:** transparent background for light and dark mode, `#7E7E7E` labels, no outer border, unmodified icon colours, added colours from the AWS brand palette only. — [AWS Networking Best Practices: Conventions](https://aws.github.io/aws-networking-best-practices/community/conventions/)
- **AWS icon licensing:**
  - "We allow customers and partners to use these toolkits and assets to create architecture diagrams", including in whitepapers, presentations, data sheets and posters. No separate icon licence is linked; only the general site terms are.
  - Packages are released quarterly (end of January, April and July; no Q4). Current download filenames are dated 07312026, implying a 31 July 2026 package.
  - Source: [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)
- AWS trademark guidelines are a separate document, and AWS may revoke the right to use AWS Marks at any time. — [AWS Trademark Guidelines](https://aws.amazon.com/trademark-guidelines) (via search summary)
- **ATT&CK licensing:** MITRE grants a "non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes". Copies must reproduce MITRE's copyright designation and licence ("This work is reproduced and distributed with the permission of The MITRE Corporation"). "MITRE ATT&CK and ATT&CK are registered trademarks of The MITRE Corporation." — [MITRE ATT&CK Terms of Use](https://attack.mitre.org/resources/legal-and-branding/terms-of-use/)
- **Developer-tool brand typography (secondary sources, varying reliability):**
  - Vercel is credited with dark-mode-first developer tooling and its own Geist typeface. — [Blake Crosley: Vercel design guide](https://blakecrosley.com/guides/design/vercel) (third-party analysis)
  - Intel One Mono is an open-source monospace designed with low-vision developers. — [VML: Intel One Mono case study](https://vml.com/cs/work/the-font-that-saves-eyes)
  - GitButler pairs monospace with editorial type to avoid the generic look. — [GitButler blog: "but-head" font](https://blog.gitbutler.com/but-head-font)
  - Style references for Bun and ClickHouse use monospace mainly for code, commands and technical output rather than all UI text. — [Refero: Bun](https://styles.refero.design/style/408a149c-702f-4442-99df-bea49d9c0d9b); [Refero: ClickHouse](https://styles.refero.design/style/bd96c1a6-32ba-42e0-bd5c-23c70a23142c) (auto-generated references, low reliability)
  - Warp uses a warm near-black rather than the category's typical cold blue-black. — [open-design.ai: Warp](https://open-design.ai/systems/warp/) (community spec, low reliability)
- **SVG in README constraints:**
  - JavaScript in an SVG shown via `<img>` is not executed; SMIL and CSS animations do render. — [tomchen/animated-svg-clock](https://www.GitHub.com/tomchen/animated-svg-clock); [GitHub Community discussion #151372](https://github.com/orgs/community/discussions/151372)
  - Inline CSS animation inside SVG for profile READMEs is a documented technique. — [egghead: SVG with inline CSS animations for GitHub profile](https://egghead.io/lessons/css-use-svg-with-inline-css-animations-to-personalize-your-github-profile)

### Inferences
- **Professional recipe:**
  - Surface: GitHub-dark-compatible near-black or a transparent background, following AWS's own transparent-background guidance.
  - Text: neutral grey (cf. AWS `#7E7E7E` labels).
  - Colour: one brand accent, plus a semantic status set used only where it means something (success, warning, failure, unknown). Each status gets a glyph and a text label, per Carbon and Dynatrace.
- **Typography:** monospace for data (tables, hex, headers, hostnames) and a sans for the name and section titles. Mono-everything plus green-on-black plus glitch or scanline effects is exactly the cliché. The repo's earlier "glitch" header commits suggest the user has already been down this path.
- **Animation budget:** one purposeful motion at most (rows arriving, a probe dot, a spinner on an in-progress run). No scrolling text walls or random hex rain, which the sources identify as meaningless film shorthand.
- **Honesty rule:** no fake IPs, CVE IDs, "alerts" or attack arcs. Every value in the header should be traceable to the API or a config file. That is what separates tool-language headers from costume.
- **Licensing:**
  - Hand-drawn neutral glyphs (circles, squares, rounded rects, padlock) imitating Zenmap/AWS/Actions grammar avoid all icon and trademark questions.
  - If official AWS icons are used, they must be unmodified (no recolouring, cropping or resizing), and a profile hero is arguably outside "architecture diagrams" use, so it is a grey area.
  - Do not use the AWS smile logo, Wireshark fin, nmap eye, Docker whale, Grafana or GitHub logos as decoration.
  - Do not label a skills grid "ATT&CK". If actual ATT&CK techniques are reproduced, include MITRE's notice.

### Gaps
- No official GitHub documentation was found in this pass on SVG sanitisation through camo, external or embedded web-font loading inside `<img>` SVGs, `prefers-color-scheme` or `prefers-reduced-motion` media queries inside SVG, or the `<picture>` theme-switching syntax (the fetched "basic formatting" page only says `<picture>` is supported). The repo's existing use of `<picture>` with media queries shows that part works in practice. Embedding fonts as base64 `@font-face` is a common workaround, but no reliable source was found.
- I found no primary source for a specific security-company brand guideline (for example a SOC vendor's published palette or type spec). Brand-level claims rest on secondary design analyses.
- AWS's exact icon licence text, beyond the "create architecture diagrams" statement and the general site terms, was not found. Treat use outside diagrams as unconfirmed.
