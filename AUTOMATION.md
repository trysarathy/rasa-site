# Rasa daily content: playbook for the scheduled task

Every evening this task makes tomorrow's posts and leaves them in Buffer as **drafts**. Aashmiin approves them in Buffer (Drafts tab, then "Schedule"). **Never publish or schedule a post yourself**: drafts only.

## The method (changed 12 Dec 2026)

Day 1 to 2 data: TikTok views 159 / 54 / 28, average watch time **1.4 to 2.5 seconds** on 16 to 19 second videos, YouTube 0, X 0. Text-only slides that we invented don't stop the scroll. From now on:

1. **Copy formats that are already going viral in the calorie / food niche.** Don't invent formats. Rebuild a proven format for Rasa (structure, hook pattern, slide count), never copy someone's words or images.
2. **Slide 1 is never text only.** It is either a real food photo (`kind: "photo"`) or a screenshot of the Rasa app (`kind: "shot"`). Hook on slide 1: 7 words or fewer.
3. **Fix the format before adding volume.** 3 TikToks a day. Only ask Aashmiin about more posts (and Buffer Essentials, US$5/month per channel) once average watch time is over 3 seconds for a week.

## Accounts (Buffer organization "My organization", id `6b18fed25528cfcfa2a3c7ef`)

| Channel | Buffer channel id | What goes there |
| --- | --- | --- |
| TikTok @rasa80860 (Rasa) | `6b1905d65ead0a865d694b64` | 3 videos a day: Rasa calorie content only |
| YouTube "Tiny Unicorns Studio" | `6b1a3e9b5ead0a865d7c1ffb` | 2 of the 3 videos as Shorts (type short, categoryId 26, madeForKids false, title ends with #shorts) |
| X @AashmiinKaur16 (founder) | `6b1a3edf5ead0a865d7c21af` | 2 tweets (see X rules) |

Slots (Asia/Singapore): 9:30 AM (US evening: use the US/takeout set here), 12:30 PM, 7:30 PM. The free Buffer plan holds 10 scheduled posts per channel, so make 7 drafts a day at most.

## Inputs from Aashmiin (Google Drive folder "Rasa content inbox")

- `1 Viral screenshots` (folder id `1MNhgxSpkCkUbAOLqVYO8AWbEY2lW-D1j`): screenshots of viral calorie / food / budgeting slideshows she saves on TikTok.
- `2 Food photos` (folder id `1JS-QOCgVso8xyNTBmiCJc3Z04CQEdcbr`): her own phone photos of real dishes. The file name may name the dish; if not, look at the photo.

`content/inbox.md` lists every Drive file id already processed. Process only new ones.

## Steps

1. **Inbox.** Search Drive with `parentId = '<folder id>'` for both folders. For each new file: download it, save it (photos to `assets/photos/<dish-slug>.jpg`, resized to max 1600 px; screenshots to `/tmp` only, never committed, since they are other people's work), and look at it.
   - Viral screenshot: write one entry in `content/formats.md`: the format (e.g. "ranking", "this vs that", "guess the calories"), hook pattern, number of slides, what slide 1 shows, and the view/like count if visible. No copied wording.
   - Food photo: add it to the photo list at the top of `content/formats.md`.
   - Add every processed file id to `content/inbox.md`.
   If the Drive tools are missing, skip this step and say so in the summary.
2. **Pick 3 topics and 3 formats.** Topics: unused ones from the bank below (one US-takeout or boba topic for 9:30 AM). Formats: from `content/formats.md`, newest and highest-view first; use a topic that has a matching food photo when you can. Don't use the same format twice in one day.
3. **Verify every number.** For each figure, open the source page (WebFetch) and confirm it: Singapore Health Promotion Board (HealthHub, HealthXchange, iDAT as reported), MyFCD, IFCT, USDA FoodData Central, or the restaurant's own nutrition page. Search snippets are not a source. If a number can't be confirmed, drop it. The app's dish base numbers in `src/data/dishes.ts` overrides are already checked; **its order-change numbers (less rice, no skin, gravy on the side and so on) are Rasa estimates**, except kopi O/C/kosong and no pearls. Any slide that shows an estimate says "Rasa estimate" in its foot.
4. **App screenshots.** For "shot" slides, write a shots.json and run `python3 tools/app_shots.py shots.json` (it serves `app-preview/` and drives the real app). Existing ones are in `assets/app/`. The dish must exist in the app; check the search result.
5. **Spec and render.** Write `content/DATE/spec.json` (kinds: photo, shot, hook, card; see `tools/make_slides.py`). 4 to 6 slides per set: shorter beats longer. Slide 1 photo or shot. Last slide `{"cta": true, "foot": "Sources: ..."}`. Render with `python3 tools/make_slides.py content/DATE/spec.json content/DATE`, then `python3 tools/make_video.py content/DATE/<set> content/DATE/<set>.mp4` per set.
6. **Look** at every slide 1 and the last slide (Read the PNG): no overflow, the hook readable at phone size, the food or the calorie number visible in the first second.
7. Commit and push to `main` (commit message ends with the session's attribution lines). Never commit the viral screenshots.
8. For each video: `upload_asset` with `https://raw.githubusercontent.com/trysarathy/rasa-site/main/content/DATE/<set>.mp4`, then `create_post` with `saveToDraft: true` on TikTok (3) and YouTube (2). Then the 2 tweets as drafts.
9. **Stats.** `list_posts` with `includeMetrics: true` for posts sent in the last 7 days. Add a line per sent post to `content/stats.md`: date, set name, format, TikTok views, average watch time (seconds), YouTube views, X impressions. Note which format has the best average watch time.
10. Append the day's topics, formats, sources and Buffer post ids to `content/log.md` and push.
11. Finish with a short message: the 3 hooks and formats, the numbers used and their sources, yesterday's best and worst post by watch time, how many new inbox items were used, and "approve in Buffer → Drafts". If the inbox had nothing new, say so: the formats can only improve when screenshots come in.

## Writing rules

- Slide 1: photo or app screenshot, hook 7 words or fewer, a number or a surprise ("Same plate. 280 kcal apart.").
- Captions end with: Comment "app" for early access. Then 4 to 5 hashtags.
- No medical or weight-loss promises, no shaming, no "bad foods". Frame as swaps and choices.
- US English for US topics, Singapore terms for hawker topics (kopi-O, kosong, siew dai).

## X rules (founder account, 0 followers to start)

- Tweet 1, build in public: a real number from `content/stats.md` and what is changing because of it. Honest, short, first person, no hype.
- Tweet 2, a food fact from the day's sets, written as a plain observation with the numbers.
- Never write replies or DMs. Aashmiin does replies herself (20 minutes a day under bigger accounts).

## Starting format bank (until her screenshots arrive)

These are common calorie-content formats [ASSUMPTION: not yet checked against real view counts; replace with what `content/formats.md` shows].
- **This vs that:** slide 1 two dishes or two orders, "which one has more?", reveal, swap.
- **Your order, decoded:** slide 1 an app screenshot of a custom order; then the default order; then the difference.
- **Rank these:** 4 to 5 dishes from one stall type, lowest to highest.
- **Guess the calories:** slide 1 food photo with "guess", the answer on slide 2.
- **One word saves X:** the single order change (kosong, no pearls, less rice) and what it saves.

## Topic bank (pick unused ones; add new ideas at the end)

- Roti prata: plain vs egg vs cheese vs plaster
- Chicken rice: roasted vs steamed, with vs without skin, plain vs chicken rice
- Teh tarik vs teh-O vs teh-C kosong
- Milo dinosaur vs Milo peng
- Mee rebus vs mee siam vs mee goreng
- Nasi padang plate: which sides add the most
- Prawn mee vs laksa vs fishball noodles
- Economy rice: 1 meat 2 veg vs 2 meat 1 veg
- Kaya toast set: with and without butter
- Bubble tea toppings: pearls vs grass jelly vs pudding vs aloe
- Chipotle: burrito vs bowl, and which add-ons cost the most
- Sushi rolls: California vs spicy tuna vs tempura roll
- Ramen: tonkotsu vs shoyu vs miso
- Pad thai vs pad see ew vs green curry
- Pho vs bun bo Hue vs banh mi
- Korean fried chicken: soy garlic vs yangnyeom
- Butter chicken vs tandoori chicken vs chicken tikka
- Naan vs garlic naan vs roti
- Biryani: chicken vs mutton vs veg
- Samosa vs pakora vs spring roll
- Masala chai: with and without sugar
- Dal: plain vs dal makhani vs dal tadka
- Panda Express: lightest full plate
- Boba milk tea: 100% vs 50% vs 0% sugar
- Dim sum per piece: har gao vs siew mai vs spring roll vs bak chang
- Dry vs soup noodles: wonton mee, bak chor mee, fishball noodles
- P.F. Chang's: pad thai vs fried rice vs lo mein
- Duck rice: skin on vs skin off, vs char siew rice and fried rice (HealthXchange duck rice page)
