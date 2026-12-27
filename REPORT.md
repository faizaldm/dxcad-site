# Report

## Session with the owner, 26 December 2026 (item 4039)

- Done: 4039 (two trial pages for advertisements, trial/brief-to-drawings.html and trial/flat-patterns.html: the
  advertisement's headline, one picture, "Download for Windows", "Email myself the link" for readers on a phone,
  the trial terms and the updates form, all in the home page's own words and links).
- For the owner: point each advertisement at its page (the addresses are in the pull request). Owner check 17: on
  a phone, press "Email myself the link" and see your mail app open with the download page's address.
- Decisions: in DECISIONS.md.
- Blocked: nothing.
- Tests: 800 passed, 1 skipped (the no-token check) in 84 s (without -n; pytest-xdist is not installed in this session).

## Session with the owner, 25 December 2026 (item 4038)

- Done: 4038 (cookie-free visit statistics with Cloudflare Web Analytics, switched on by one token in the build
  script; the privacy notice made to match it, and its hosting sentence corrected: GitHub hosts the site, we keep no
  log). The first version, channel links for a Cloudflare proxy that does not exist, was reverted (DECISIONS.md).
- The owner created the Web Analytics site and gave the token; it is set, so every page counts visits once merged
  (owner check 16: confirm 0 cookies and the first visits in Cloudflare).
- Blocked: nothing. Merge note: 4037 (PR 3) and 4038 both add to the end of BACKLOG.md and DECISIONS.md.
- Tests: 767 passed, 1 skipped (the no-token check) in 95 s with the token set; 768 passed without one; without -n (pytest-xdist is not installed in this session).

## Session with the owner, 20 December 2026 (item 4037)

- Done: 4037 (the download page shows the home page's download buttons first, the 30-day trial as the pricing
  table words it, and no longer the past "Trial until 16 November 2026" or the "names no downloadable file" line).
  One existing assertion changed with the behaviour: with no files in latest.json the page no longer says so
  (test_download_page_lists_exactly_latest_jsons_files); nothing loosened.
- Built on auto/growth-videos (4036, pull request 2), so the two merge one after the other without conflicts.
- Decisions: in DECISIONS.md.
- Blocked: nothing.
- Tests: 769 passed in 85 s (without -n; pytest-xdist is not installed in this session).

## Session with the owner, 19 December 2026 (item 4036)

- Done: 4036 (two more walkthroughs, picture links to YouTube, and links to the three series playlists, in the
  home page's video section; no embed, no script).
- Decisions: in DECISIONS.md.
- Blocked: nothing.
- Tests: 762 passed in 128 s (without -n; pytest-xdist is not installed in this session).

## Session with the owner, 14 December 2026 (items 4030 and 4031)

- Done: 4030 (the home page's version lines follow latest.json, held by a test) and 4031 (the "Watch an AI agent
  design with DX-CAD" section: the video's title picture and two links to YouTube, no embed).
- Added, open: 4032 (comparison pages, waiting for data/compare/) and 4033 (a project library, waiting for
  data/projects/).
- Decisions: the owner's growth-plan exceptions of 14 December 2026 are in CLAUDE.md; 4030 and 4031 in DECISIONS.md.
- Blocked: nothing.
- Also 4034 (the hero picture, rendered in Blender) and 4035 (the hero slider). Tests: 760 passed (without -n; pytest-xdist is not installed in this session).

## Run audit, 7 November 2026 (item 4019)

Range audited: every commit after 1ff1333 (the owner's data/ commit, 09:44), 2e2aa18 to 2a8228d: the 18 items 4001 to
4018 and the four queue commits. Checked by reading each commit's diff and by searching the tree.

| Commit | Finding | What was done |
|---|---|---|
| d3c344c (4018) | One `pytest.skip`: the test that runs the gallery's filter script skips where node is not installed (not installed here). It carries its reason in the test. | Kept, explained. The script is also held by a test that reads it (`test_the_filter_script_reads_the_tags_the_page_writes_and_sets_what_the_page_styles`). Owner check 2 in docs/qa/owner-checks.md covers the behaviour. |
| d3c344c (4018) | One assertion changed: the count of gallery links now matches the new `<li data-tags=...>` markup. | Same strength; nothing loosened. |
| 7d7aa5e (4015) | Test changed: the big picture in the size-limit test is now the second picture (the first is now eager, not lazy). | Same rule, same limit (300 KB); nothing loosened. |
| 0940f1e (4011) | Two expected file lists gained `search.json`; one pound sign written as an escape. | The new generated file is expected; the escape keeps the test file ASCII; nothing loosened. |
| eaf3d08 (4008) | Expected file list gained `releases.xml`. | As above. |
| all | Assertions removed, tolerances changed, tests left out by a marker or name, other skips or xfails: none. The 300 KB and 4.5 : 1 limits were set once (4001, 4009) and never changed. | none needed |
| all | Debug prints, TODO, FIXME: none (the script's only prints are its `--check` and `--all` messages). | none needed |
| all | Files over 1 MB: none in the repository. | none needed |
| all | Text that is not ASCII in any file this run added or changed (pictures excepted): none. | none needed |
| all | A person's name: none in this run's files. The owner's own pages (home, SDK pages, product pages) carry the owner's GitHub account name in links to the SDK docs; they are not from this run. The git sign-off lines carry the owner's name and address, as the owner's `-s` rule makes them; the 18 `Co-Authored-By: Claude` trailers are the harness's attribution. | Explained; history not touched. |
| all | Another CAD product's name: the home page's "Works beside ..." row and two later lines name one, with a trademark notice (owner's own text, before this run; copied into search.json); data/core/gui.md names a third-party software package in its About window row (read-only; shown on docs/gui.html and in search.json). | Not mended: the rules keep the pages "as they are" and forbid editing data/. Owner decision, in docs/qa/owner-checks.md section 14. |
| all | An email address: the company support address is in the footer of every page and the home page's structured data. It was in the owner's footer before this run; FOOTER in the build script copies it. | Not mended, same reason; owner decision, section 14. |
| README.md | Stale: did not name tutorial.html, releases.xml, download.html, faq.html or shortcuts.html, and said the footer comes from index.html. | Mended; `test_readme_names_every_file_the_script_makes` fails if a file the script makes is not named. |
| 4001 to 4018 | CHANGELOG line: this repository has no CHANGELOG; no item has a help text beyond its page. | Not started (see DECISIONS.md, 4019): each item has its entry in DECISIONS.md and its commit subject. |

Each ticked item has a test that fails without its change. Done by making the change undone in a temporary copy of the
site (the page deleted, a link broken, a tag removed, a width removed, a README step renamed and so on) and running
the suite; all 18 failed, naming a test:

| Item | Change undone in the copy | First failing test |
|---|---|---|
| 4001 | a link to a file that is not there | test_check_passes_on_the_committed_pages |
| 4002 | a change in releases.html | test_check_passes_on_the_committed_pages |
| 4003 | examples/bracket.html deleted | test_example_description_is_the_scripts_first_docstring_line[bracket] |
| 4004 | fabrication.html deleted | test_check_passes_on_the_committed_pages |
| 4005 | README's "Publish" step renamed | test_readme_names_the_three_steps |
| 4006 | tutorial.html deleted | test_check_passes_on_the_committed_pages |
| 4007 | og:title removed from index.html | test_a_new_example_gets_a_page_and_a_picture |
| 4008 | releases.xml deleted | test_check_passes_on_the_committed_pages |
| 4009 | the skip link's words changed | test_a_new_example_gets_a_page_and_a_picture |
| 4010 | docs/gui.html deleted | test_check_passes_on_the_committed_pages |
| 4011 | search.json deleted | test_search_json_lists_every_page_in_the_sitemap_with_title_and_headings |
| 4012 | 404.html deleted | test_check_passes_on_the_committed_pages |
| 4013 | download.html deleted | test_check_passes_on_the_committed_pages |
| 4014 | the JSON-LD type changed | test_check_passes_on_the_committed_pages |
| 4015 | every width removed from gallery.html | test_check_passes_on_the_committed_pages |
| 4016 | faq.html deleted | test_check_passes_on_the_committed_pages |
| 4017 | shortcuts.html deleted | test_check_passes_on_the_committed_pages |
| 4018 | a gallery tag changed | test_check_passes_on_the_committed_pages |

Full passes: the whole suite has no slow marker, so "slow" is the whole of it. Before the audit's own edits, two
parallel passes (`-n 4`, 47 s and 44 s) and two serial passes (129 s and 125 s) each gave 479 passed, 1 skipped.
No test passed once and failed once, so no flaky test was found. After the audit's edits: 484 passed, 1 skipped
(`-n 4`, 35 s). A final pair of passes is recorded in the night run entry below.
