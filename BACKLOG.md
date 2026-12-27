# Backlog: DX-CAD's website

Written by the owner. Each item: what to build, then the Accept line its tests check.

- [x] 4001. The site's checks: every page parses, every link and picture resolves, the sitemap matches the pages (S)
  The site has no tests. A link or a picture renamed in one page breaks quietly.
  - tests/test_pages.py: every .html page parses (html.parser), has one title, a meta description, a canonical link
    to its own address on https://dxcad.designmatix.co.uk/, lang="en-GB"; every internal href and src resolves to a
    file here; every img has alt text; sitemap.xml lists exactly the pages a visitor can reach (and robots.txt names
    it); no page is over 300 KB with its pictures.
  - Whatever fails on the pages as they are is mended in the pages, each mend named in REPORT.md.
  Accept: tests/test_pages.py passes on every page; a page with a broken link, a missing alt or a page left out of
  the sitemap (made in a temporary folder) fails it, naming the page and the reason.
- [x] 4002. Release pages: what each DX-CAD release brought, in plain words, made from the release notes (S)
  - scripts/build_pages.py (standard library only) makes releases.html from data/core/RELEASE_NOTES.md: one section
    per release, newest first, its date and its lines in plain words, linked from the index's footer and in the
    sitemap. --check answers whether every page it makes is as committed.
  Accept: tests/test_build_pages.py: releases.html is what the script makes from data/ (--check passes); it has a
  section for every release in data/core/RELEASE_NOTES.md with its date; changing a line of a copy of the data in a
  temporary folder changes the page. tests/test_pages.py passes.
- [x] 4003. A gallery: every example of DX-CAD with its picture and its script (M)
  The examples (data/core/examples, with their pictures in data/core/gallery) show what a model.py is: a page each
  sells the "model as a script" idea better than a paragraph.
  - gallery.html: every example's picture with its one-line description (the script's first docstring line); a page
    each, examples/NAME.html: the picture (light, and the dark one where there is one), the description, the whole
    script shown as text (escaped), and how to open it in DX-CAD. Pictures copied into img/gallery/ by the script.
  - Made by scripts/build_pages.py; in the sitemap; linked from the index.
  Accept: tests/test_build_pages.py: one page per example in data/core/examples, each with its picture, its text and
  its whole script; --check passes; tests/test_pages.py passes.
- [x] 4004. A page for each add-on, Fabrication and Drafting Pro, from what is public already (S)
  - fabrication.html and drafting-pro.html: what each does in plain words, its commands and its trial and licence
    words, taken only from what the site's own pages and data/core/gui.md already say (nothing from the add-ons'
    private repositories); pictures already in img/ where they fit; linked from the index and from each other; in
    the sitemap. Made by scripts/build_pages.py.
  Accept: tests/test_build_pages.py: each page's trial and licence words are the ones in data/core/gui.md; every
  command named on a page is named in data/core/gui.md; --check passes; tests/test_pages.py passes.
- [x] 4005. A release refresh in one command, and how to publish, for the owner (S)
  - scripts/build_pages.py --all remakes every page made from data/ and the sitemap; README.md says, in plain words,
    how the owner refreshes data/ (DX-CAD's release notes and the public SDK's docs) after a release, runs the script and the tests,
    and publishes (merge into main; GitHub Pages serves main).
  Accept: tests/test_build_pages.py: --all on a copy with a new release added to data/ adds its section to
  releases.html and nothing else changes; README.md names the three steps.

- [x] 4006. "Your first part in ten minutes": a tutorial page from the public SDK docs (S)
  - tutorial.html: from installing DX-CAD to a bracket with four holes exported as STEP, every command and number as
    data/ (the release notes and the public SDK docs) gives them; nothing from a private repository. Made by
    scripts/build_pages.py, in the sitemap, linked from the index.
  Accept: tests/test_build_pages.py: every command on the page appears in data/; --check passes; tests/test_pages.py
  passes.

- [x] 4007. Every page carries Open Graph and Twitter card tags, and the checks hold them (S)
  - og:title, og:description, og:url (its canonical address), og:image (a picture already in img/) and twitter:card on
    every page, made by scripts/build_pages.py where it makes the page.
  Accept: tests/test_pages.py fails on a page without them (made in a temporary folder) and passes on every page.

- [x] 4008. An Atom feed of the release pages (S)
  - releases.xml: one entry per release from data/core/RELEASE_NOTES.md, newest first, linked from releases.html's
    head; made by scripts/build_pages.py (standard library only).
  Accept: tests/test_build_pages.py: the feed parses as Atom with its required elements, one entry per release with
  its date; --check passes; tests/test_pages.py passes.

- [x] 4009. Accessibility checks on every page: headings in order, contrast, a skip link, named links and buttons (S)
  - tests/test_pages.py also checks: headings never skip a level; the text and background colours the site's CSS gives
    each kind of text reach WCAG AA contrast (computed in the test); every page starts with a "Skip to content" link;
    every link and button has a name a screen reader can say; no img alt is a file name. Whatever fails is mended in
    the pages or in scripts/build_pages.py, each mend named in REPORT.md.
  Accept: tests/test_pages.py passes on every page and fails, naming the page and the rule, on a page made wrong in a
  temporary folder for each rule.

- [x] 4010. The public SDK's docs as pages of the site, made from data/ (M)
  - docs/NAME.html for each public SDK doc in data/ (its index, gui, limitations and the rest copied there), made by
    scripts/build_pages.py with a small Markdown reader of its own (standard library only: headings, paragraphs,
    lists, code blocks, links, emphasis), in the site's style, links between them made to work, a docs index linked
    from the main page, all in the sitemap. Public material only.
  Accept: tests/test_build_pages.py: a page for each doc in data/, each heading and code block of the source there;
  --check passes; tests/test_pages.py passes.

- [x] 4011. A search page that works with no server and no library (M)
  - search.json made by scripts/build_pages.py (each page's title, address, headings and words), and search.html with
    plain JavaScript: results as you type, the matching words shown in their sentence; it works offline from the files
    alone. Linked from every page's header.
  Accept: tests/test_build_pages.py: search.json lists every page in the sitemap with its title and headings; the page
  loads no script from elsewhere; --check passes; tests/test_pages.py passes.

- [x] 4012. A 404 page and one footer on every page, made by the build (S)
  - 404.html in the site's style with links to the main pages (GitHub Pages serves it for a missing address); every
    page's footer the same, from one place in scripts/build_pages.py.
  Accept: tests/test_build_pages.py: every page's footer is the same and has the main links; 404.html exists and is
  left out of the sitemap; --check passes; tests/test_pages.py passes.

- [x] 4013. A download page from the public latest.json: version, files, sizes and checksums (S)
  - download.html made by scripts/build_pages.py from data/'s latest.json: the current version and date, each file
    with its size and its SHA-256 where latest.json gives one, and what to do with each; linked from every header; in
    the sitemap.
  Accept: tests/test_build_pages.py: the page lists exactly latest.json's files with their sizes and checksums; a
  changed latest.json in a temporary folder changes the page; --check passes; tests/test_pages.py passes.

- [x] 4014. Structured data on the main and release pages, and a dark theme that follows the system (S)
  - JSON-LD (schema.org SoftwareApplication) on index.html and releases.html with the name, the operating systems, the
    version and the download address from data/; a prefers-color-scheme: dark style that keeps 4009's contrast; a
    print style for the docs pages.
  Accept: tests/test_pages.py: the JSON-LD parses and names the version in data/; both themes reach AA contrast by
  4009's check; --check passes.

- [x] 4015. Pictures sized for the web: each img with its width and height, lazy loading below the fold (S)
  - Every img gets width and height (read from the file by the standard library), loading="lazy" except the first
    picture of a page, and no page over 300 KB with its pictures (4001's rule) kept.
  Accept: tests/test_pages.py fails on an img without width and height and passes on every page; --check passes.

- [x] 4016. A questions page from the public docs: what DX-CAD does and does not do, in plain words (S)
  - faq.html made by scripts/build_pages.py from data/'s limitations.md and gui.md only: a question and a short answer
    each, linked to the docs page that says more; in the sitemap and the footer.
  Accept: tests/test_build_pages.py: every answer's link goes to a page here; every limitation in limitations.md has
  its question; --check passes; tests/test_pages.py passes.

- [x] 4017. A keyboard shortcuts page from the public gui.md (S)
  - shortcuts.html: every shortcut gui.md names, grouped as gui.md groups them, made by scripts/build_pages.py; in the
    sitemap and the footer.
  Accept: tests/test_build_pages.py: the page lists exactly the shortcuts in gui.md; --check passes;
  tests/test_pages.py passes.

- [x] 4018. The gallery filtered by what each example shows (S)
  - Each example in gallery.html gets tags from its script (sketch, sheet metal, assembly, mates, drawing ...), read
    by scripts/build_pages.py from the calls the script makes; buttons filter the gallery in plain JavaScript; with no
    JavaScript every example still shows.
  Accept: tests/test_build_pages.py: each example's tags match the calls in its script; --check passes;
  tests/test_pages.py passes.

- [x] 4019. Run audit: everything this run committed, checked for what would surprise the owner's testing (M)
  The owner's rule (7 Nov): the build he tests must hold no or minimal surprises.
  - For every commit on this branch since 7 November 2026, 09:40: tests added or changed to skip or xfail, assertions
    taken out, tolerances changed, a test left out of the suite by a marker or a name, debug prints, TODO or FIXME
    added, files over 1 MB, text that is not ASCII, a person's name or another CAD product's name. Each finding mended
    at its cause, or explained in REPORT.md in words the owner can check.
  - Each item ticked this run has its CHANGELOG line, its docs or help words where a user meets it, and at least one
    test that fails without its change.
  - Then the whole suite in its full passes (slow and serial too), twice, and any test that passed once and failed
    once is a flaky test, mended (never retried away).
  Accept: REPORT.md has the audit as a table (commit, finding, what was done); nothing loosened, skipped or excluded
  without a reason written there; both full passes pass; the flaky tests found, if any, are named and mended.

- [x] 4020. The owner's test list for the website: what tests cannot see, step by step (S)
  - docs/qa/owner-checks.md (new or added to): every manual check this run's items left under REVIEW in REPORT.md,
    each with exact steps, what should be seen, and where; a second list of what is already checked automatically (by
    which test), so the owner spends his time only where a test cannot look; the checks ordered by risk, the riskiest
    first.
  Accept: every REVIEW manual check of this run is in the list with steps and an expected result; the automatic list
  names a test for each entry.
- [x] 4021. Daily download counts from GitHub's running totals (S)
  The owner wants the downloads counted day by day, with no tracking on the pages.
  - scripts/download_stats.py (standard library only) adds each day's running total of every release file to
    stats/totals.csv and remakes stats/README.md: downloads by day and by kind for 60 days, and the totals so far.
  - .github/workflows/download-stats.yml runs it daily at 05:17 UTC, and by hand, on a branch "stats" of its own;
    main is never touched.
  Accept: tests/test_download_stats.py: a day is a file's total less the day before; a new file counts its whole
  total on its first day; a lower total counts as none; a second run on one day replaces that day; drafts are left
  out and every page of releases is read; the report is ASCII and names the totals.
- [x] 4022. An optional "email me updates" form beside the download buttons (S)
  A plain HTML form (no script needed) posting one address to the licence service's subscribe address, which sends
  a confirmation email and keeps the address only once it is confirmed; a line under it says what the address is
  used for and links the privacy page. Waits on the licence service's subscribe endpoint (dx-licence item, queued
  15 November 2026); build it once that endpoint is live, with its exact address and answers.
  Accept: tests/test_pages.py: the form is on the home page, posts to the endpoint's https address, has a labelled
  email field, needs no script, and links /privacy.html; every other check still passes.
- [x] 4023. Flat-pattern pages, one per shape family, from data/fabrication/ (owner, 24 Nov 2026) (M)
  The public pack from DX-CAD Fabrication's docs/site-pack copied into data/fabrication/ (owner's approval, 24
  November); scripts/build_pages.py makes flat-patterns/index.html and a page per family: name, what it is, both
  sizes with their inputs, every piece's flat as a picture with its developed sizes, its DXF, DXF R12 and SVG, and a
  3D view; a link to the trial and to the Fabrication page; no price, no method, no other product's name.
  Accept: tests/test_flat_patterns.py; every page passes pagecheck; the 3D views carry noindex and a canonical link
  to their family page and stay out of the sitemap and the search; the whole suite passes.
- [x] 4024. The Fabrication page's link to the flat patterns as a button beside the trial's (owner, 25 Nov 18:45) (S)
  The owner could not find the sentence's link; a "Free sample flat patterns" button now sits in the page's button
  row, and the sentence under it gives the number of shapes from the pack.
  Accept: fabrication.html has the button and the sentence; the whole suite passes.
- [x] 4025. An Architecture add-on page, coming soon, linked from the home page's card (owner, 25 Nov 18:49) (S)
  architecture.html made by scripts/build_pages.py from what the site already says of the add-on (the home page's
  card, the comparison table's Building rows, DX-CAD Pro); no price, no commands until data/core/gui.md has an
  Architecture section, when it joins the other add-on pages.
  Accept: tests/test_architecture_page.py; pagecheck passes; the whole suite passes.
- [x] 4026. The Fabrication layout page links to the flat patterns too (owner, 25 Nov 18:53) (S)
  fabrication-layout-software.html, the page the owner reaches from search, gets the "Free sample flat patterns"
  button beside See pricing, and the link in its Read more line.
  Accept: both links resolve; the whole suite passes.

- [x] 4028. The release tests read the newest release from the notes, so a new release copied into data/ passes (28 Nov 2026)
  DX-CAD 0.1.9's dry run 9 failed in its website job on four tests of test_build_pages.py that named 0.1.7, its date
  and one of its lines. They now take the newest release from data/core/RELEASE_NOTES.md, and the two that add a
  release add a made-up 9.9.9 of 31 December 2099 above it, so the release workflow's copy of a new release's notes
  never collides with them.
  Accept: the suite passes on today's data and with 0.1.9's notes copied into data/core and the pages made again.

- [x] 4029. The add-on downloads on the home page point at v0.1.6, where the wheels are (29 Nov 2026)
  The 0.1.9 release's link step moved every download link to v0.1.9, the add-on wheels too, but the add-ons were
  not copied to that release, so Fabrication and Drafting Pro gave a 404. They point at v0.1.6 again, where the
  same files are.
  Accept: every download link on the site names a file its release holds; the whole suite passes.

- [x] 4027. The Architecture add-on's launch: its full page from data/architecture/, and "coming soon" off the site (owner, 25 Nov 19:30) (M)
  architecture.html from the add-on's own product text and command list (data/architecture/, the owner's approval),
  with the launch renders as they arrive (img/architecture-uk-*.png); the home page's card, comparison table,
  trial, pricing and add-on downloads name Architecture as on sale. Waits for the owner: the Stripe links (DX-CAD
  with Architecture, the add-on alone), the prices confirmed, the add-on's wheel on the downloads release, the
  renders. On branch architecture-launch until then.
  Accept: tests/test_architecture_page.py; the buy buttons are the owner's Stripe links; the whole suite passes.

- [x] 4030. The home page's version lines follow latest.json (14 Dec 2026) (S)
  The hero and the download section said "Version 0.1.7, 20 November 2026" while every download was 0.1.10.
  Accept: tests/test_growth.py: each "Version X" line on the home page names data/core/latest.json's version and
  date; the whole suite passes.

- [x] 4031. "Watch an AI agent design with DX-CAD": a video section on the home page (owner, 14 Dec 2026) (S)
  A section under the hero: what the agent drew (the 384 kW cooling skid), the video's title picture linking to
  the video on YouTube, and a link to the channel. No embed, no script (CLAUDE.md, Growth plan).
  Accept: tests/test_growth.py: the section has a heading, its picture has alt text and links to the video, nothing
  in it is an iframe or a script; tests/test_pages.py passes.

- [ ] 4032. Comparison pages, one per product, from data/compare/ (owner, 14 Dec 2026) (M)
  Waits for data/compare/NAME.md, written by the owner (or by Claude with the owner's approval): the product, its
  strengths and limits for sheet metal and fabrication, its price as published, and the source of each fact.
  - compare/NAME.html made by scripts/build_pages.py: a table of the facts with their sources, DX-CAD's facts only
    from data/ and the site's pages, a trademark notice; linked from a compare/index.html; in the sitemap.
  Accept: tests: every fact row has a source link; DX-CAD's prices match the pricing table; --check passes.

- [ ] 4033. A project library: one page per design an agent made with DX-CAD, from data/projects/ (owner, 14 Dec 2026) (M)
  Waits for data/projects/NAME/ (brief.md, a picture, the drawing PDF's first sheet as a picture, the video link).
  - projects/NAME.html and projects/index.html, made by scripts/build_pages.py; in the sitemap and the search.
  Accept: tests: one page per folder, each with its picture, brief and video link; --check passes.

- [x] 4034. The hero picture: the turbofan as an isometric cut-away in its nacelle, rendered in Blender (owner, 14 Dec 2026) (S)
  The flat side view gave way to an isometric picture of the same showcase model built in full (nacelle and
  cowls on, the display sector cut away), path-traced in Blender: img/turbofan-isometric-cutaway.jpg, 1440 x 900.
  Accept: tests/test_growth.py: the hero's picture is that file, with its size and alt text, under 300 KB;
  tests/test_pages.py passes.

- [x] 4035. The hero picture becomes a slider of models made with DX-CAD (owner, 14 Dec 2026) (S)
  The turbofan, the DX-ICS 400 skid and the DX-ATS 250 train the agent designed, and the inline-four example, each
  rendered in Blender in the same studio light at 1440 x 900. The slides scroll sideways and snap with no script;
  the page's own short script adds arrows, dots, the arrow keys and a turn every 4 seconds (6 at first; the owner asked for 4) (none when the reader
  asks for reduced motion; it stops at the first touch, hover or focus).
  Accept: tests/test_growth.py: every slide has its picture (alt text, under 300 KB) and caption in the HTML,
  the turbofan first; the buttons are hidden without the script; tests/test_pages.py passes.

- [x] 4036. More walkthroughs and the Short series in the home page's video section (owner, 19 Dec 2026) (S)
  Under the cooling skid video: the hybrid power container and the exhaust after-treatment walkthroughs, each its
  title picture linking to the video on YouTube with its title and length, and one line of links to the three
  series playlists. No embed, no script (CLAUDE.md, Growth plan).
  Accept: tests/test_growth.py: every picture has alt text, its size and links to its video; three playlist links;
  nothing in the section is an iframe or a script; the whole suite passes.

- [x] 4037. The download page offers the files, and no past trial date (owner, 20 Dec 2026) (S)
  download.html said "Trial until 16 November 2026" and that the release "names no downloadable file", and sent
  visitors to pip: a link from a video or a search landed on a page with no download button, the day downloads
  rose to 25. It now shows, first, every download block of the home page that carries a release file's button
  (Windows, the add-ons, macOS and Linux), as the home page has them, with the licence line; the trial as the home
  page's pricing table words it; latest.json's trial date only when it is not before the release; the files table
  only when latest.json lists files.
  Accept: tests/test_build_pages.py: every home page download button is on the page, before pip; the trial words are
  quoted from the home page; a past trial date is not shown and a later one is; moving the home page's links moves
  the page's; a home page without its buttons or trial row stops the build; the whole suite passes.

- [x] 4038. Cookie-free visit statistics, and a privacy notice that matches the site (owner, 25 Dec 2026) (S)
  The owner wants to see which places bring visitors (LinkedIn, YouTube, search). Cloudflare was never put in front
  of the site, so nothing counts visits today, and the privacy notice spoke of a 30-day access log the site's owner
  does not keep. Cloudflare Web Analytics counts visits per page and per referring site with one script and no
  cookies, without changing the domain's DNS.
  - scripts/build_pages.py adds the script before </body> on every page while ANALYTICS_TOKEN holds the site token,
    and none while it is empty; the privacy notice's three marked blocks (this website, who else receives data,
    legitimate interests) are made to match. The notice now says GitHub hosts the site and keeps its own logs, and
    that we keep none.
  Accept: tests/test_analytics.py: with no token no page has the script and the notice says the site runs no
  analytics; with a token every page has it once before </body>, the 3D views none, and the notice names Cloudflare
  Web Analytics and Cloudflare as processor; a notice missing a block fails the build; the whole suite passes with a
  token set as without.

- [x] 4039. Trial pages for advertisements: one headline, one picture, one button (owner, 26 Dec 2026) (S)
  The advertisements sent visitors to the home page and then to download.html, which lists every installer: no use
  on a phone, where most of them read the advertisement, and neither page opens with the advertisement's promise.
  - trial/brief-to-drawings.html and trial/flat-patterns.html, made by scripts/build_pages.py (TRIAL_PAGES): the
    advertisement's headline, the home page's own sentence under it, "Download for Windows" (the home page's
    installer link, so each release moves it), "Email myself the link" (a mailto: link with no address, which opens
    the reader's own mail with the download page's address; first on a narrow screen, by CSS), the trial as the
    pricing table words it, one picture with the home page's alt text, three points, and the home page's updates
    form. No price, no script, no embed. Every quoted sentence must still be on the home page, or the build stops.
  Accept: tests/test_trial_pages.py: each page passes the site checks and is in the sitemap; its one button is the
  home page's installer link, and moving that link moves the pages; the mailto: link names no address and carries
  the download page; every sentence, the trial words, the picture's alt text, the form and the video link are the
  home page's; no price, script or embed; a home page without a quoted sentence stops the build; the whole suite
  passes.
