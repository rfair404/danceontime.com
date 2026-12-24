# 2027 Thursday classes: schedule, poster and social

Everything for the Thursday classes that start January 7, 2027. **All drafts: nothing has been posted, printed or sent.**

**The copy is a draft in Russell's plain style.** He first asked for outlines only (2026-12-22), then on 2026-12-24 asked for the details filled in, written like him rather than like an AI: short, direct sentences modelled on his own Facebook posts, facts only. A `NEED:` note marks a fact only he has (how people pay, the Demo / Party Night's time, what he wants from the MMCC, workshop details).

| File | Use |
|------|-----|
| `_data/classes.yml`, `schedule.md` (repo root) | The roster and the site's `/schedule/` page |
| `facebook-ads.md` | Facebook ad campaign draft: audience, placements, three ads, optional Demo / Party Night flight. Budget left blank |
| `thursday-classes.md` (repo root) | Promo page at `/thursday-classes/`: both classes, the six weeks, and the week-seven Demo / Party Night |
| [poster/](poster/) | Window poster: `thursday-classes-letter.pdf` (8.5 x 11in) and `thursday-classes-tabloid.pdf` (11 x 17in), each with 0.125in bleed. Proofs in `poster/proofs/` |
| [line-dance-program/](line-dance-program/) | Teaching notes for the 8:00 line class: step sheets, history and music for Cowboy Motion, Cowboy Boogie, Any Man of Mine, Copperhead Road and the Madison, plus a proposed week-by-week plan in its README |
| [social-posts.md](social-posts.md) | Facebook and Instagram posts with a dated posting calendar |
| [social/](social/) | `thursday-classes-square.png` (1080 x 1080) and `thursday-classes-story.png` (1080 x 1920) |
| [mmcc-one-page/](mmcc-one-page/) | `mmcc-one-page.pdf`: one printable page to present to the MMCC (classes, details, what we ask of them). Rebuild with `./mmcc-one-page/build.sh` |
| [mmcc-listings.md](mmcc-listings.md) | Calendar, newsletter and social copy to send to MMCC |

Rebuild after editing `poster/poster.html` or `social/*.html`:

```bash
./poster/build.sh && ./social/build.sh
```

Needs `chromium`, `pdftoppm` and Python with Pillow and `qrcode`.

## Roster

| When | Class | Time | Format | Price |
|------|-------|------|--------|-------|
| Every Thursday | Swing & Two Step Lessons | 7:00 – 8:00 PM | 6-week series, Jan 7 to Feb 11 | $120 per series |
| Every Thursday | Country Line Dancing Lessons | 8:00 – 9:00 PM | 6-week series, Jan 7 to Feb 11 | $120 per series |
| Occasional Saturdays | Swing & Two Step Workshop | 4 hours | One day | not set |

Venue: The Hall on Foster, behind the Madison-Morgan Cultural Center (MMCC), Madison, Georgia.

## Where the facts come from

- Line dances for the 8:00 class (Cowboy Motion, Cowboy Boogie, Any Man of Mine, Copperhead Road, The Madison): Russell, 2026-12-22; he dropped the Electric Slide on 2026-12-23 in favour of Cowboy Boogie, relayed from the line-dance program session. The dance list is his; the week plan and choice of versions in `line-dance-program/` are proposals he has not confirmed. Customer materials name the dances only.
- Swing at 7:00, line at 8:00, and "The Hall on Foster (behind the MMCC)": Russell, 2026-12-20.
- Price: $120 per 6-week series (Russell raised it from $60 on 2026-12-24).
- One-hour lessons, both starting Thursday, January 7, 2027, "Swing and Two Step" rather than "Country Swing": Russell, 2026-12-15 and 2026-12-16.
- Phone 404-954-0429: confirmed by Russell, 2026-12-21. It replaces (706) 431-8290 from the December 15 notes.
- February 11 as the last night is worked out from six Thursdays in a row with no week off.

## Check before anything goes out

Each of these changes the copy if it is wrong.

- **Contact page.** The live contact page still says 770-401-9039. The fix is commit `2233c75` on `claude/business-card-prompt-ea98df`, not merged yet.
- **Class name.** The 7:00 class is written "Swing & Two Step". If it is Swing only, drop "& Two Step" in `_data/classes.yml`, the poster, the graphics and the posts.
- **Demo / Party Night.** Russell added it on 2026-12-22 as "a 7th week practice party" and renamed it on 2026-12-24: a full line dance demo, a swing demo and social dancing, "tell your friends". February 18 is worked out as the Thursday after week six. Its time, whether it is one party for both classes, and whether the class price covers it are not stated, so the page gives none of them. The poster and social graphics don't mention the party yet.
- **Drop-in practice hour.** Thursdays 9:00 to 10:00 PM, DJ'd, songs by request (Russell, 2026-12-24; he first wrote "8-9", which is the line class, and confirmed 9:00-10:00). Its price, whether it is open to people outside the classes and whether it runs on February 18 are not stated. The MMCC one-pager now shows the room as 7:00 to 10:00 PM.
- **Both classes for $160.** One class is $120. The line class is a third of its price, $40, for anyone taking Swing & Two Step, so both are $160 instead of $240 (Russell, 2026-12-24; earlier the same day $168, then $160). No drop-in price is written.
- **No week off.** If a Thursday is skipped, the February 11 end date moves.
- **How people sign up and pay** is written only as "call or text to save your spot".
- **Joining after week one** is not mentioned. The weekly reminders don't invite new dancers.
- **No street address** for The Hall on Foster is given anywhere.
- **The site must ship first.** The poster QR code and every post point to danceontime.com/schedule, which shows the theme's placeholder timetable until this branch is merged.
- "Come solo or bring a partner" on the 7:00 class assumes partners rotate.
- The PDFs are RGB. Ask the printer for a proof if the red (`#e5261f`) has to match, and scan the QR code on a printed copy.

## On hold

- Saturday workshop: date, time and price are `[BRACKETS]` in the copy. It shows on the site as "Dates to be announced".
- Dropped "for now" by Russell: Friday Night Line Dancing, Salsa & Bachata Lessons, Social & Practice Hour, Salsa & Bachata Workshop.
