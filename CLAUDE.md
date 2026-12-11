# Titan Gas Fireplace site — read this first, every session

Last updated: Nov 12, 2026. Ads are approved, launch is close. The goal now is ads and a landing page that turn clicks into calls.

## 1. Where things are

- **Variation B preview (latest, version 35):** https://claude.ai/artifact/WJaoKgT5RbftBo6TeX39Lg
- **Main page preview (chimney & fireplace: wood-burning focus, gas too), built Nov 15:** https://claude.ai/artifact/1QdrGwQS8t4ifzv4LB2w7n
  - made by `scripts/mainpage.py` from the finished gas page (same design, map, city personalization; own headline, problems, services, FAQ)
  - files: `site/main-src/` (img is a link to `variant-src/img`), `site/main-built/index.html` (preview), `site/production-main/` (live build)
  - Nov 20: refocused on wood-burning chimneys and fireplaces (sweeps, inspections, repairs). Gas appears only in a few spots (one problem card, one service card, one FAQ, the conversion card). No gas brand strip, no 'I smell gas' question, no pellet card.
  - Chimney repairs the owner listed Nov 20 (shown in the repair card and a 'Chimney repairs we do' strip): crown, flashing, brickwork, tuckpointing, waterproofing, damper installation, cap replacement, chase covers, storm collars, pipe replacement, new installations, and more.
  - Nov 20: headline is "Chimney Problems? Get It Swept, Inspected, and Fixed Without a Surprise Bill." The steps section says "Here's Exactly What Happens When You Call." (owner: don't shout 'free' on this page; it attracts price shoppers).
  - Crew slideshow (Nov 29): ONLY the owner's own chimney photos c01..c10 (`site/variant-src/img/c*.jpg`, alt texts in `scripts/mainpage.py`); the old gas photos are off this page. Nov 30: c01-c05, c08 (phone inspection), c09 (liner + cap), c10 (roofing crew, owner said include it), c11 (company van with a homeowner) are in; c06 (chase cover pipe sealing) and c07 (brick waterproofing) still need their files. Frame is the wide photos' shape (1200x670). Fixed 4:3 frame for every photo (owner, Nov 30: a frame that changes size looked sloppy); photos show in full, leftover space is a soft blur of the same photo.
  - Nov 30: problems subtitle and 'Helpful' tip removed. Problems subtitle and the 'Helpful, not required' tip are removed (owner: not needed).
  - Nov 30: the 6 big service cards and the repair strip are replaced by a "Services We Do" section (id work): 9 compact tap-to-call rows. Nov 30: "Our Work" before/after photos above it, shown plainly side by side with Before/After tags and the job name (owner: nothing interactive, easy for older visitors). Jobs: chase cover replacement, chimney sweep, flashing replacement, crown rebuild. Pairs listed in `scripts/beforeafter.json`; files `site/variant-src/img/ba-*-before|after.jpg`, split from the owner's side-by-side photos. FAQ cut to 7: inspection free, area, how often to clean, smoke back, water leaks, gas too, price first.
  - CONFIRMED by the owner Nov 20: the inspection is free for chimneys and wood fireplaces too. Reviews and photos on it are still the gas page's.
- **Roofing page DRAFT (a separate roofing company in Washington), built Nov 15:** https://claude.ai/artifact/Vtkv9jxP92K7hMBU4SRFJv
  - made by `scripts/roofpage.py` from the main page; output `site/roofing-built/index.html` (no live build yet)
  - all of Titan's proof is removed (reviews, 849/4.9, map, photos, video, owner, phone, hours, logo, cities). Unknown facts show in [brackets]. City personalization is off until the service area is known.
  - needed from the owner: company name, phone, hours, service area, offer (free roof inspection is ASSUMED), license #, real reviews, photos, logo.
- **The other chat's preview** is a separate version. Nothing done here touched it.
- **This zip (`titan-build.zip`)** holds everything needed to rebuild Variation B from scratch. The build reproduces version 35 byte for byte.
  - `site/original/index.html`: the original page from your first zip (the starting point).
  - `site/variant-src/`: the Variation B page plus `img/` (job photos, testimonial video, poster, reviewer photos).
  - `site/production/`: the LIVE build (index.html + img/ + js/ + README.txt for the campaigner). Made by `scripts/prod.py` at the end of `build.sh`. Sent to the campaigner as `titan-gas-fireplace-live.zip` on Nov 12, 2026. Private view: https://claude.ai/artifact/VvHwykt9bgp3h3pKUuVVWm
  - `site/variant-built/index.html`: the preview build, with all photos built in (about 11 MB). **Preview only. Do not put this file live.**
  - `scripts/`: the build steps (see section 5).
  - `research/Washington chimney competitor teardown.md`: the competitor report and plan.

## 2. Standing rules (from you, never break)

1. Treat the current version as exact. Change only what you ask for, keep everything else identical, and update the same preview link.
2. Phone calls first. One short online booking request form is allowed (owner changed this Nov 20; made a booking request Nov 30: name, phone, service [gas fireplace inspection / wood fireplace inspection / chimney sweep / chimney repair], optional preferred day and time, optional note; we call to confirm): it sits in the booking box under the call button, with a small link under the hero button. It is in the live builds only when `scripts/form.json` has an endpoint; the previews show it as "not connected". No other forms, no chat widgets.
3. Offer (corrected by the owner Nov 20): only the basic VISUAL inspection is free. Extensive diagnostics and inspections, testing and repairs cost money (owner, Dec 1: always say "extensive"), with the price in writing first. Never write "free inspection" without "visual", never "Free Means Free", "no catch" or "full safety check at no charge". "Free" is not the loud selling point (it attracts price shoppers). CTA: "Call now to get scheduled".
4. No timing promises (no "same-day", no "within days").
5. Phone (425) 493-4140 (changed by the owner Nov 29; was 307-9165). Hours Sun–Fri 7:30 AM – 10:30 PM, closed Saturday. Owner: Zachary.
6. Phone-first layout. The hero is centered on phones and left-aligned on desktop.
7. Photos are always shown full, never cropped.
8. Preview pages must have the photos built in so they show in the iPhone app.

## 3. What Variation B has now (top to bottom)

- **Header:** elephant logo, "Titan Chimney & Fireplace" with "Gas Fireplace Service & Repair" under it (company name is Titan Chimney & Fireplace on every page; the line under it names the page type), "★★★★★ 4.9 from 849 reviews · Licensed & insured" (desktop), call button.
- **Hero:**
  - 4.9 · 849 reviews badge
  - "Seattle-Area Gas Fireplace Repair", or "Gas Fireplace Repair in <city>" for ad clicks from our 60 cities (Final URL suffix `loc={loc_physical_ms}&iloc={loc_interest_ms}`; IDs + 4 nearest cities in `scripts/city_ids.json`). With a known city the whole page follows it: trust strip, orange band, Where We Work heading + "We work in <city> and nearby ...", owner line, FAQ area answer, footer service area, browser title. City name only: no office claims in any city.
  - "Gas Fireplace Won't Light? Get It Working Again Without a Surprise Bill."
  - call button
  - live "Open now till 10:30 PM" status, in Seattle time
  - Jessica B. quote
- Rainier dusk scene → trust strip → problems → "Free Means Free" with booking steps → video testimonials → amber band → Puget Sound scene (ferry, floatplane, salmon) → "You See the Price Before Anything Gets Touched" → services + brands list → crew photo slideshow → **Where We Work** (job map) → owner → **morning shoreline mural** (orcas, heron, rhododendrons) → FAQ (includes area, condo, fall smell and gas smell questions) → twilight lighthouse → final call → footer (Washington outline, city list).
- **Reviews:** Jessica Brown, Mohit Parul, Ashley Scheer and Elizabeth Phelps, with photos. The pairing with each review is assumed from the order you sent; you haven't confirmed it.
- **Job map:**
  - real coastline and highways, zoom and tap, numbers that total **2,012**
  - zoom-out locked to the job area at any screen size
  - known city (Nov 15): the map glides from the region to the visitor's city (centered, dark name tag), title "Our Jobs in and Around <city>" with the job count in that view; reduced-motion visitors get the zoomed view at once
  - the numbers are your 2,012 spread by the locations of 341 jobs in the older data copy (the note under the map saying so was removed Nov 12 at the owner's request)
- **Type:** Zilla Slab headlines with Public Sans body, the only fonts (owner picked them Nov 12; the font switcher and other fonts were removed). The preview bar keeps only the ad-version switcher, for testing.

## 3b. Both Titan pages, Nov 30
- **Reviews:** one slideshow ("What Our Customers Say") on a dark navy band with a big "4.9 ★★★★★ from 849 reviews" score, white cards with an orange quote badge and the quote in the headline font (Nov 30), right after the problem cards, one card at a time with a fixed height, arrows, dots, swipe, auto-advance every 6 s. Reviews appear nowhere else (Jessica's short quote in the hero stays).
- **Online booking** (`scripts/booking.py`): its own "Book Online" section after the steps, on a dark navy band with an orange glow, white card with an orange top bar, solid orange service icons, orange selected day/time (Nov 30). Service (gas fireplace inspection / wood fireplace inspection / chimney sweep / chimney repair) -> day (next 4 weeks from tomorrow, no Saturdays) and preferred time window -> name, phone, optional email, address, city, ZIP, optional note -> summary -> "Request Appointment". A request only: we call to confirm. No prices. Links: "Prefer to book online? Pick a time" under the hero button and in the booking box. Live builds include it only when `scripts/form.json` has an endpoint. Since Nov 30 the endpoint is FormSubmit, which emails requests to the owner's inbox (one-time activation email on the first request). Later: the owner's CRM app endpoint replaces it.

- **Before/after photos** (`scripts/baviews.py`, data `scripts/beforeafter.json`): plain side by side, nothing to drag. Main page: chase cover, sweep, flashing, crown. Gas page (Nov 30, above its service cards, "Our Work, Before and After"): gas log set cleaning & repair, gas fireplace cleaning & repair. Each photo keeps its full width (never trimmed); the pair's columns follow the photos' widths.

- **Gas page matches the chimney page** (owner, Nov 30), via `scripts/gaspage.py`, the LAST step for the gas page (the chimney page is made from the shared base `tmp/s3.html` before it): no problems subtitle, no 'Helpful' tip, "Our Work" before/after (wood-to-gas conversion, gas log set, gas fireplace cleaning) + 9 tap-to-call gas services + brands strip, FAQ cut to 7 (gas-smell answer always kept).
- Chimney page before/after order (owner): chimney sweep, crown rebuild, chase cover replacement, flashing replacement, wood-to-gas conversion.

- Dec 1: 3 more reviews in the slideshow (7 total), quoted word for word; names from the owner: Ashley Williams (flue cleaning & sealing, rv5), Jack Toland (gas fireplace repair, wedding photo rv7), Annie Garcia (chimney inspection, rv6). Jessica Brown has a new photo (rv1).
- Dec 1: reviewer photo + name stacked and centered at a fixed spot at the bottom of every review card (no movement between reviews). Video capped so it fits one phone screen with the header and sticky bar. Chimney page booking order: chimney sweep, chimney repair, wood fireplace inspection, gas fireplace inspection (gas page keeps gas first).

- Dec 1: the owner section ("My Name Is on Every Job") and the Where We Work job map section are REMOVED from both Titan pages (owner: corny, unnecessary), via `scripts/dropsections.py`. The map scripts are gone too; the live builds no longer have js/map.js. The 60-city list went with the map section (the footer still names the service area).

- Dec 1 hero (`scripts/heroslim.py`, both pages): one-line kicker ("Seattle-Area Chimney Service" / "Seattle-Area Gas Fireplace Repair"; ad visitors "Chimney Service in <city>"), short gold line ("Swept, Inspected, and Fixed. No Surprise Bill." / "Get It Working Again. No Surprise Bill."), one offer line "Free visual inspection. Written price first.", button shows just "(425) 493-4140" on one line, note line "Open now · A real person answers". Goal: call button fully visible on the first phone screen.

- Dec 1 (`scripts/conv.py`, both pages, from the competitor study): hero has two buttons side by side (Call (425) 493-4140 + Book Online / Pick a time); trust strip "No-Mess Guarantee" (replaced "Upfront price") and "Licensed, bonded & insured · L&I Lic."; a "What We Check on Your Visit" checklist (9 items per page) + "You get: photos, honest explanation, written price; approve right there or take your time" + No-Mess Guarantee badge, with one small season line. Titan has NO third-party certification (no CSIA/NFI) and NO stated workmanship warranty: never claim either. "Meet your technician" was skipped (owner).

## 4. Decisions already made

- **No pellet stoves anywhere** (owner, Nov 30): don't mention them on any page, not even to say we don't do them. The map's service mix shows chimney 54% and gas fireplace 42% only.

- **Two landing pages only** (Nov 12; replaces the old six-service-page plan). Same name on both: Titan Chimney & Fireplace.
  1. **Main page: chimney & fireplace.** Focus on chimneys and wood fireplaces, but also covers gas fireplaces, because many gas owners search "fireplace service near me", "chimney service near me" and similar.
  2. **Gas fireplace page** (this Variation B). People searching "gas fireplace" have one, so no chimney or wood focus. It says gas fireplaces are the specialty and that we also take care of what they sit in (chimney or vent, firebox).
- No keyword swapping on one page.
- No made-up data. Map counts come from real job locations (scaled to the 2,012 total you gave).
- Washington symbols live inside the scenes, not as stickers on sections.
- "Watch our year" was removed: keep it simple.

## 5. How to rebuild in the next session

1. This repo is the build (no zip needed).
2. Run `bash build.sh` from the repo root.
3. The result is `site/variant-built/index.html`. To update the same preview link, publish it to https://claude.ai/artifact/WJaoKgT5RbftBo6TeX39Lg (read the artifact first, then publish with that URL).
4. Change content in `scripts/local.py` (most of the page copy, map, reviews, symbols), `scripts/rebuild.py` (core sections), `scripts/mapui2.py` (the job map) and `scripts/mural.py` (the shoreline mural).
5. For test screenshots, the next session needs `npm install leaflet@1.9.4 leaflet.markercluster@1.5.3 @fontsource/zilla-slab @fontsource/public-sans playwright` inside `scripts/`. The map library files are already included.

## 6. Launch checklist: do these before turning on ad spend

**A. The page that goes live**
1. Pick which version goes live: this chat's Variation B or the other chat's version.
2. ~~Make a **production build**~~ DONE Nov 12 (`site/production/`; real PageSpeed score still unchecked until it is live):
   - separate image files, compressed
   - testimonial video loads only when tapped
   - remove the yellow preview bar (font and ad switchers)
   - remove the keyword-swap script
   - load only the chosen font
   - Target: under 2 seconds on a phone. Check with PageSpeed Insights.
3. Domain and hosting: tell me where it lives. Link the Google Business Profile website to it.

**B. Tracking (without it you can't tell which ads make calls)**
1. Google Ads conversion: **"Calls from ads"**, counted from 60 seconds.
2. Google Ads conversion: **"Calls from website"**, using a Google forwarding number swapped onto the page for ad visitors, counted from 60 seconds. The page's phone links are all `tel:+14254934140`, so a swap script can find them.
3. Later: send booked or sold results from Titan Office back to Google Ads (offline conversion import), so Google bids toward booked jobs, not just calls.

**C. Ads that match the page**
1. Ad schedule: Sun–Fri 7:30 AM – 10:30 PM only. Calls outside those hours are wasted money.
2. Location: "Presence: people in or regularly in" your area, Marysville area to Tacoma area (the 60 cities on the page).
3. Every ad group's headlines should use the words its landing page uses: free inspection, written price, the problem (won't light, pilot, clicking, smell). Each service ad group should point to its own service page once those pages exist.
4. Add call assets, sitelinks to the service pages, callouts (Free inspection, Written price first, 4.9★ from 849 reviews, Licensed & insured) and structured snippets (Services: Repair, Pilot light, Annual service, Inserts, Conversions).
5. Negative keywords from day one: jobs, salary, DIY, how to, manual, parts, Home Depot, Lowe's, used, for sale, rent, wood stove (if you don't do those) and electric fireplace (if you don't do those).
6. Spend ramp: about $400/day for the first week, $800/day the second, then $1,333/day if cost per booked call holds. Check in Keyword Planner that Washington gas fireplace searches can absorb $1,333/day.

**D. Page accuracy (fix before ads, or reviewers and customers will catch it)**
1. **Who does repairs:** your techs inspect and clean (access panel and glass), and installs are done by insured subcontractors. The page says "we fix," which is fine for the company, but don't claim your own techs do installs. Add one line if you want: "Installs done by licensed, insured partners."
2. **849 reviews / 2,012 jobs** are company-wide, all services. The report recommends a small "all services" label so a gas fireplace page doesn't overstate.
3. **Free-inspection promise block** (top recommendation in the report), placed under the offer:
   - what the inspection checks
   - photos of anything wrong, taken in your fireplace
   - written price first, with no work or payment unless you say yes
   - second opinions welcome
   - your WA L&I license number

## 7. Inputs still needed from you

1. Domain and hosting for the live site.
2. ~~WA L&I contractor license number~~ TITANAD757LQ (from the owner, Nov 20). On both Titan pages: trust strip, crew list, footer. Never on the roofing draft.
3. Warranty length on work (the report recommends a written term; most competitors have none).
4. Can (425) 307-9165 receive texts? (A "call or text" option lifts calls.)
5. Confirm the review-to-name pairing (Jessica / Mohit / Ashley / Elizabeth).
6. ~~City list~~ confirmed Nov 12 (60 cities, Snohomish / King / Pierce). Confirm the brands list (Heat & Glo, Lennox, Majestic, Napoleon, Regency, Mendota, Travis, Valor, Heatilator, Kozy Heat).
7. Google review link (for "See all reviews") and the Google-only count, if you want it shown separately.
8. The final ad copy and keywords you got approved, so the next session can check that ads and page match.
9. Optional: a Titan Office backup, to rebuild the map from all 2,012 real jobs. Not required: the current map already totals 2,012.

## 8. What to build next (in order)

1. Production build + tracking (sections 6A and 6B): needed before spend.
2. Promise block + license number + "all services" label (6D).
3. ~~The main chimney & fireplace page~~ BUILT Nov 15 (`scripts/mainpage.py`). Free chimney inspection confirmed Nov 20. Still needs: chimney reviews, chimney photos.
3b. ON HOLD (owner said wait, Nov 29): a 4-step "process" section for chimney builds and repairs, like `research/refs/process-section-reference.png` (dark panel, 4 icons on a connecting line: inspection, planning, repair, final check). Main page only. Build only when the owner says go; use Titan's own words, no copied text.
4. Ad copy check against the pages (message match), plus a phone booking script for whoever answers the calls.
5. After 2 weeks of data: cut keywords with no booked calls and test a second hero headline.

## 9. Starting a new Claude Code session on this repo

The owner opens this repo in Claude Code and types one line. The session must then:
1. Read this file and follow section 2 exactly.
2. Read the full handover doc: https://claude.ai/artifact/JtpmWv8ABmPhiRQYpbffAw (whole history, decisions, competitor findings, learnings).
3. Run `bash build.sh` and check that `site/variant-built/index.html` still matches the v35 preview and `site/production/` matches the campaigner's zip.
4. Continue with section 8: call tracking, then the page accuracy items (6D). Ask only for the inputs in section 7 that the next task needs.

Replies to the owner: bottom line first, short plain words, exact button names, one clear path, and end every reply with "What this step does / What actually changes".

- Dec 1 (`scripts/ux2.py`, both pages, from the ServiceTitan article): "Our Work" (before/after + services) moved right after the reviews; phone call bar shows "★★★★★ 4.9 · 849 reviews"; two "We never..." lines removed (push you to decide, leave a mess). Booking: street address optional (city + ZIP still required). Chimney page only: headline "Chimney Inspection, Sweep & Repair in <city>" ("in the Seattle Area" without a city), gold line "Done Right by a Local Crew. No Surprise Bill.", kicker line removed; hero background is the Titan van photo (c11) instead of the kneeling tech (gas page keeps the tech photo).
- Dec 1: reviews compacted on phones (ux2.py): smaller heading/score/badge, photo + name side by side under a thin line, long reviews show 5 lines with "Read full review" (words never changed). Section ~460px tall on a phone (was ~720).
- Dec 1: "What We Check on Your Visit" box removed from both pages (owner: don't want it); the crew photos + "Local Technicians in Your Home. Not a Call Center." section moved into its place, right after the steps/call box (ux2.py). Order now: hero, problems, reviews, Our Work, steps, crew, book online, video, price, FAQ, final call.
- Dec 1 section order, both pages (owner; `ux2.reorder`): top, trust strip + sign, VIDEO, reviews, Our Work (before/after photos only), steps + Book Your Visit, Book Online, price promise ("You See the Price Before Anything Gets Touched", moved under Book Online by the owner), crew photos + Local Technicians (license), amber band + Sound scene, FAQ, mural, "Services We Do" (tap-to-call list, own section, kept for search relevance; gas brands strip with it), lighthouse scene, final call. Problem cards REMOVED from both pages. The roofing draft is built from the chimney page before this reorder (`tmp/main-pre-reorder.html`).
- Dec 1: video has no iPhone/browser controls any more (they got stuck on screen after "Tap for sound"). Own controls (ux2.py): tap video = pause/play with a short icon, thin orange progress line, "Watch again" at the end.
- Dec 1 steps section, both pages (ux2.py): no subtitle; steps (owner's words, compacted) "You call / A real local person answers. **Not a call center.**" "We book your visit / We go over your situation, match you with the right technician, and set a day and time." "Inspection time / Our specialist checks your fireplace and chimney (gas page: your gas fireplace and its vent), then gives you everything you need to make a smart decision."; tip shortened to "Tip: if someone else helps decide, have them there. You'll get every answer in one visit."; compact on phones, smaller gap after Our Work. Roofing draft now built from the chimney page snapshot taken before ux2 (`tmp/main-pre-reorder.html`).
- Dec 1 (owner OK'd, competitor-style but short; `ux2.cards`): every before/after job in "Our Work" is a service card: job name, photos, 3 short points (POINTS in ux2.py, Titan's own words; owner to correct anything off), Call Now + Book Online buttons. "Services We Do" list shows names only (small tiles, 2 columns on phones).
- Dec 1: "Services We Do" has 10 tiles on each page so the 2-column grid ends even (2 columns on desktop too): chimney page added "Brickwork & tuckpointing" (from the owner's repair list); gas page added "Glass & gaskets" (cloudy glass cleaned, worn gaskets replaced).
- Dec 1 (launch night): FAQ "Do you come to my area?" removed from both pages (the page already shows the visitor's city); chimney page FAQ adds "Do you repair chimneys and fireplaces?" (owner's words: everything chimney from the bottom up, own scaffolding, licensed/bonded/insured, trained, fair price, clean work) and the smoke answer ends "We'll do our best to find the exact cause when we come to your house."; footer service area = "<city> and nearby <4 cities>, and more" (no "60 cities"; fallback "Snohomish, King, and Pierce counties"). Winter-hours line at the very top of both pages: "Winter hours: we answer until 10:30 PM, Sunday to Friday, for urgent fireplace and chimney calls." (phones: one short line). Call buttons checked fully on the first phone screen for all 60 cities on both live builds (long city names get a slightly smaller headline). Campaigner package: `deliver/titan-landing-pages-live.zip` (chimney-fireplace/ + gas-fireplace/ + START-HERE.txt; README rewritten in scripts/prod_README.txt).
- Dec 1: chimney page "Our Work" order: Chimney sweep, Chimney restoration (NEW: ba-restore-*, points: bricks crumbling/cracked/stained · worn-out mortar · old crown and flashing letting water in), Crown rebuild (NEW photos from the owner; points now include "Moss growing on top of the chimney"), Chase cover, Flashing, Wood-to-gas. Zip rebuilt.
- Dec 1: campaigner guide (friendly, full: which page for which ad group, upload steps, city logic incl. iloc-before-loc priority, tracking, FormSubmit activation, ad rules, checklist): published https://claude.ai/artifact/4qeBHKkEKBKaTzAaAXpKUk (source scripts/campaigner_guide.html); also in the zip as CAMPAIGNER-GUIDE.html with city-examples/ pictures.
- Dec 1: phone sticky call bar's small line now alternates every 4 s (fade) between "★★★★★ 4.9 · 849 reviews" and "❄ Winter hours: open till 10:30 PM, Sun–Fri" (owner: the top winter line was easy to miss). Reduced-motion visitors see the reviews line only. Zip rebuilt.
- Dec 11: chase cover replacement pair replaced with the owner's new photos (blue siding chase, rusty top -> new stainless cover; before cropped from a phone screenshot; after zoomed in on the chase at the owner's request, which also drops the camera stamp). First point now "Rust spots on top of the chimney cover". Zip rebuilt.
