# Slowlife Family Farm website

Plain static site (no build step) for www.slowlifefamilyfarm.com.
Owner: Carlo Montesanti, with Jessie. Audience: American-English-speaking travelers. Goal: send people to book.

## Files
- `index.html` — homepage, kept short: hero film and food-journey text, the day in seven movements, the game, price, links to the other pages, booking
- `the-sunday-lunch.html` — the day in seven movements, price at a glance
- `organic-garden.html` — the garden and its films
- `the-old-table.html` — Back to the Old Table
- `films.html` — films and the Instagram photo row (not linked from the menus; Carlo removed it)
- `cook-with-us.html` — Cook with us: the cooking, in six steps (in the top menu)
- `reviews.html` — guest reviews (not linked from the menus; Carlo removed it)
- `our-story.html` — the tradition, Carlo and Jessie
- `plan-your-visit.html` — where we are, FAQ, contact
- `terms.html` — terms and agreements (includes photo/video consent)
- `privacy.html` — privacy and cookies
- `assets/css/site.css`, `assets/js/site.js`, `assets/img/`, `assets/video/`
- The top strip, menu, footer and booking bar are repeated in every page: change them in all pages together.

## Standing rules
1. "Slowlife" is always one word.
2. American English. Short, warm, plain sentences.
3. Not a technical cooking class: "a food journey into Sicilian tradition". Frame the cooking as "the real cooking class of Italy is the Sunday lunch": a grandmother shares her best recipes, we cook 10 to 15 dishes together (wild fennel fritters among them) and run a ravioli workshop. Not everything is cooked on the fire.
4. The ancestral table game is the heart of the day. Never explain its rules; keep it a surprise. Frame it as sharing, not wine.
5. Location: "near Canicattini Bagni" plus drive times only. The exact meeting point is shared after booking.
6. No BBC / Netflix claims. No tours or hikes. No product promotion. No newsletter.
7. Videos matter: show them big, never as small thumbnails.
8. Price €150 per adult, €75 per child aged 2 to 13, under 2 free. 9:30 AM to 3:30/4:00 PM. Do not state the number of guests anywhere on the site.
9. Use only the farm's own photos and videos for the farm, its food and its people. Exception: Journal articles about other places (towns, sights, reserves) get photos from Wikimedia Commons, with photographer, link and license in the caption. Never use a Wikimedia photo to show the farm.
10. Everything must be responsive, always. Every photo, video, text block, menu or section that is added or changed has to work from a 320px phone to a 1920px monitor: no sideways scrolling, no clipped or overlapping text, no media wider than its frame. Check at phone, tablet and desktop widths before publishing.
11. Contact buttons ("Email us your dates", WhatsApp) always go underneath the video, never above it (Carlo, Dec 24, 2026).

See `TODO.md` for what is still open.

## Journal (www.slowlifefamilyfarm.com/journal/)
- Source: `journal-src/articles/*.json` (one file per article) and `journal-src/build.py`. Run `python3 journal-src/build.py` from the repo root; it writes `journal/`.
- Publishing: commit to `main`, then `git branch -D journal; git subtree split --prefix=journal -b journal; git push -f origin journal`, then call the Hostinger connector operation `hosting_git_deploy-website-repository` with username `u896473139`, domain `slowlifefamilyfarm.com`, repository_url `https://github.com/carlomontesanti1-cpu/Slowlife-Family-farm.git`, branch `journal`, directory `journal`. Clone with full history first (`git fetch --unshallow`). If the deploy says "divergent branches", the split history does not match the server: do not split; instead `git fetch origin journal`, make a commit with `git commit-tree $(git rev-parse main:journal) -p <the last deployed commit> -m "..."`, push that commit to `refs/heads/journal` and deploy again (Dec 24, 2026: the deployed commit is ff67d1a, so build on `origin/journal`). This only touches `public_html/journal`. Never deploy to the document root: `public_html/blog` holds the WordPress blog.
- Carlo's standing instruction (Dec 2, 2026): for every Journal article, search Wikimedia Commons for photos of the places named and add them without asking him. Use `journal-src/wikimedia.py` to search; download the 1280px thumbnail from upload.wikimedia.org with pauses (the site rate-limits); look at each photo before using it; credit in the caption.
- Carlo's standing permission (Dec 2, 2026): Journal articles may use any photo from his Google Drive folder of Instagram photos (via the Google Drive connector), as well as the photos already in `assets/img`. Never the tree-roots photo. Prefer food, garden, table and landscape; avoid close-ups of children's faces in articles published without review.
- Carlo's rule (Dec 2, 2026): every section title (h2) in a Journal article has a photo directly under it, except "Questions and answers". Set it in the article JSON as `section_photos` {heading: photo key}; photo alt and caption live in `journal-src/photos.json`, Wikimedia credits in `journal-src/credits.json`. The build prints `NO PHOTO under:` for any heading without one.
- Main site pages (root HTML, `assets/css`, `assets/js`): upload single files with the Hostinger connector operation `hosting_files_generate-upload-url` (TUS upload with curl to `*.hstgr.io`, which is on Carlo's network allowlist). Upload CSS and JS before HTML. Never delete or overwrite `blog/` or `journal/`.
- The full Brand DNA (Business Type, Brand Voice, Target Audience, Service Area, Topics to Avoid, 15 Key Themes) is in `journal-src/BRAND-DNA.md`: read it before writing any article, and take topics from its Key Themes.
- Article rules: the Brand Voice, Target Audience, Topics to Avoid and Key Themes agreed on Dec 1, 2026: we/you, American English, short plain sentences, no exclamation marks, no long dashes, answer first, name towns, sights and dishes only (never businesses), mention our day once, end with questions and answers, never invent facts, prices or reviews. Leave out the word "organic" until Carlo decides. Two articles a week at most.
- Give every article a short `seo_title` (about 40 characters, the search phrase first) in its JSON: the build uses it for the browser title, and keeps the full `title` on the page.
- Check every page at 320, 768, 1280 and 1920 before publishing.
