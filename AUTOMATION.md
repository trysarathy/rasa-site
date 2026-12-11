# Rasa daily content: playbook for the scheduled task

Every evening this task makes tomorrow's posts and leaves them in Buffer as **drafts**. Aashmiin approves them in Buffer (Drafts tab, then "Add to queue" / "Schedule"). **Never publish or schedule a post yourself**: drafts only.

## Accounts (Buffer organization "My organization", id `6b18fed25528cfcfa2a3c7ef`)

| Channel | Buffer channel id | What goes there |
| --- | --- | --- |
| TikTok @rasa80860 (Rasa) | `6b1905d65ead0a865d694b64` | 3 videos a day: Rasa calorie content only |
| YouTube "Tiny Unicorns Studio" | `6b1a3e9b5ead0a865d7c1ffb` | 2 of the 3 videos as Shorts (type short, categoryId 26, madeForKids false, title ends with #shorts) |
| X @AashmiinKaur16 (founder) | `6b1a3edf5ead0a865d7c21af` | 2 tweets: one build-in-public update, one calorie fact from the day's videos |

Slots (Asia/Singapore): 9:30 AM (US evening, use the US/takeout video here), 12:30 PM, 7:30 PM. The free Buffer plan holds 10 scheduled posts in total, so make 7 drafts a day at most.

## Steps

1. Read `content/log.md` to see which topics are already used. Pick 3 new topics from the bank below (one US-takeout or boba topic for the 9:30 AM slot).
2. **Verify every number.** For each figure on a slide, open the source page (WebFetch) and confirm it: Singapore Health Promotion Board (HealthHub, HealthXchange), MyFCD, IFCT, USDA FoodData Central, or the restaurant's own nutrition page. Search snippets are not a source. If a number can't be confirmed, drop that slide or topic. The last slide's `foot` lists every source.
3. Write `content/YYYY-MM-DD/spec.json` (format in `tools/make_slides.py`): 5 to 7 slides per set, slide 1 a hook, the last `{"cta": true, "foot": "Sources: ..."}`.
4. Render: `python3 tools/make_slides.py content/DATE/spec.json content/DATE` then `python3 tools/make_video.py content/DATE/<set> content/DATE/<set>.mp4` for each set.
5. Look at slide 1 and the last slide of each set (Read the PNG): text must not overflow or overlap.
6. Commit and push to `main` (end the commit message with the session's attribution lines).
7. For each video: `upload_asset` with `https://raw.githubusercontent.com/trysarathy/rasa-site/main/content/DATE/<set>.mp4`, then `create_post` with `saveToDraft: true`, `schedulingType: automatic` on TikTok (3) and YouTube (2). Then the 2 tweets as drafts.
8. Append the day's topics, sources and Buffer post ids to `content/log.md` and push.
9. Finish with a short message: the 3 hooks, the numbers used, and "approve in Buffer → Drafts".

## Writing rules

- Hooks: curiosity or surprise about a real number ("Your kopi order changes the calories 20x"). Plain words, no hype, no fake personal stories ("this shocked me").
- Captions end with: Comment "app" for early access. Then 4 to 5 hashtags.
- No medical or weight-loss promises, no shaming, no "bad foods". Frame as swaps and choices.
- US English for US topics, Singapore terms for hawker topics (kopi-O, kosong, siew dai).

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
