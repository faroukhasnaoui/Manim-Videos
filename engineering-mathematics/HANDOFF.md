# Handoff: Engineering Mathematics series

Written on 27 December 2026 from the chat where Farouk and Claude planned the series and built the first
part of Arithmetic. Read it with `CLAUDE.md`, `engineering-mathematics/GUIDE.md` and
`engineering-mathematics/docs/SERIES_PLAN.md`. If this file and the code disagree, trust the code and tell
Farouk.

## 1. The project

- Farouk makes YouTube lessons with Python and Manim. One repo, two series:
  - `leetcode-the-weird-way/` (alias `leetcode`): Ep01 to Ep03 are finished, with his own recorded voice.
    Ep04 (Knight Dialer) wasn't recorded when we last looked.
  - `engineering-mathematics/` (alias `engmath`): **the current work.**
- Goal of engmath: teach mathematics for engineers in English, from zero, directly and clearly.
- Source: Stroud & Booth, *Engineering Mathematics*, 7th ed. Later, advanced series from Kreyszig,
  *Advanced Engineering Mathematics*, 10th ed.
- Plan: 42 topics in 9 series (playlists), 84 videos. Each topic has a lesson (odd episode) and an
  exercises video (even episode). Ep01 = Arithmetic, Ep02 = its exercises, Ep03 = Introduction to algebra.

## 2. Farouk's rules

**Teaching**
1. Educational and direct. No hype, no story-style hooks, no trailer.
2. Cover everything in the book's programme and explain why each rule works. A long video is fine.
3. Each topic: picture, then rule, then worked example, then a common mistake when there is one.
4. Mind map: shown at the start, one branch lights up after each section with its key rule, complete at the
   end as the summary.
5. Connect topics with a real question: "We saw X. But why Y? To answer that, we need Z." Don't force it.
6. If something needs another video, say so before it starts and show that video's title.
7. Always say and show the name of a theorem, law or principle.
8. No practice questions inside a lesson. The exercises video has them.
9. Exercises are like the book's but changed: other numbers and situations, solved step by step.
10. End of a lesson: full map, announce the exercises video, then the question that leads to the next lesson.
11. Never copy text, figures or problems from the books.

**Shorts**
12. Build every topic so it can become a short of about 30 to 60 s: it stands alone, starts at the question,
    ends on the result, starts and ends on a clean screen, and has large centred visuals. "We saw that..."
    is a separate voice line outside the short. Add each one to `[[shorts]]` in `episode.toml`.

**Way of working**
13. Show the plan or headlines first. Build after he agrees, one section at a time.
14. Don't render unless he asked for that section or for a render. A draft is 480p.
15. He reviews by line number ("s3_12: too fast") or by time.
16. Don't change parts he has already approved without asking.
17. Explain things in simple English, step by step, with the exact commands to run.

**Videos, one at a time (27 December 2026)**
18. The Arithmetic folder is `01-Arithmetic`, a topic and not an episode (never write "Ep01" for it; `EP=01` in the
    commands is only its number). It is split into short videos, 1.0 to 1.8: see "YouTube structure" in `docs/SERIES_PLAN.md`.
19. For each video: build it, show a 480p preview, wait for his approval of the video **and its map**, then
    fill its `[[videos]]` block (title, hook, summary, key_points, tags, thumbnail,
    chapters) and a `caption` for each of its `[[shorts]]`, run `make video V=` (1080p, transcript, shorts,
    thumbnails, posts) and `make schedule V=`, look at the pictures and texts, update the table in `docs/SERIES_PLAN.md`, run `make tidy` (he wants no
    drafts in `output/`), commit and push. Only then start the next video.
    Also add the approved map to the students' page: copy the PNG and a 1200 px JPG to `site/maps/`, add an
    `<article id="1.x">` in `site/index.html` (descriptions link to `#1.x`), commit, `make site`. Never publish a map he hasn't approved. Every video
    description links to https://faroukhasnaoui.github.io/Manim-Videos/ . Later, with 3 or 4 maps: an optional
    newsletter form there (Kit), offering all the maps as one PDF.
20. Each video ends with a one-page revision map, then "next video: 1.x" stays on screen for 6 s (YouTube's end
    screen). The map's content is `REVISION` in `scenes/arith.py`, used by the scene and by the students' PNG
    (`scenes/maps.py`).
21. When you reach a video, replace "Section two", "in section five" and similar in its lines: s2_01, s2_18,
    s3_01, s3_15, s3_35, s4_01, s5_01.
22. **Every video from now on ends by mentioning the like button and the subscription, in a natural way** (Farouk, 28 December 2026).
    - One or two short, calm sentences, linked to what the viewer just learned or to the next video. For example: "If this
      video helped you understand decimals, hit the like button. And subscribe, so we can learn powers together in
      the next video."
    - Change the words in each video. No hype, no begging, no "smash the button", no "share and comment".
    - It is its own voice line, the last one, after the question that leads to the next video. So it stays outside the
      shorts. Small "Like" and "Subscribe" signs appear with it, with "next video: 1.x" (`self.like_subscribe()` in `scenes/arith.py`), and leave room for the end screen.
23. **Music** (Farouk, 28 December 2026): our own marimba piece, made by `tools/music.py`. Each `[[videos]]` block chooses it:
    - `music = "lesson"`: under the welcome sentence, gone before the explanation, and again after the last word. Never
      under the explanation. Its shorts get a very quiet bed. Use it for every lesson from 1.3 on.
    - `music = "intro"`: under the whole video. **Every introduction video of a series uses it**, because it is not a
      lesson. Its shorts have no music.
    - 1.1 and 1.2 have no music: they were already scheduled. Don't add the line to them, or they are mixed again.
24. **Calendar reminders** (Farouk, 28 December 2026): each topic (playlist) has one file, `publishing/reminders/<topic>.ics`,
    made by `tools/reminders.py`. `make schedule` updates it. When something comes up that he must do by hand later, add it as
    `todo = ["..."]` to that video, run `make reminders`, commit, and tell him what changed. Keep it short: only what we talked about.
    The first event is the **next thing to post** (Farouk, 2 January 2027): the soonest post not ticked in `PLAN.md`, or the next free
    video day when everything is ticked. Only this one rings 3 days before. So when he stops at a posting limit and says what is
    left, leave those posts unticked, tick the others, run `make reminders`, and tell him the date and to import the file again.

## 3. Voice and credits

- `VOICE=me` uses his recordings, `VOICE=ai` uses ElevenLabs, `VOICE=mix` uses his line if it exists, else
  AI. The default is in each `series.toml`: `me` for leetcode, `ai` for engmath.
- **Only `make tts` spends credits. Never run it without his OK.** Run it with `DRY=1` first (free) and tell
  him the number of lines and characters. Rendering is always free.
- Never open, print or commit `.env`. Never ask for the API key.
- A changed line costs only that line. Changing the voice, model, speed, stability or similarity makes every
  line cost again.
- **Never renumber existing voice lines**, because every shifted line would have to be paid for again. Give
  a new line the next unused number of its scene (after `s3_53` comes `s3_54`), wherever it is in the scene.
  The order in the code decides when it plays.
- `voice-ai/` is ignored by Git and costs credits to remake. Never delete it.
- Write narration for a voice: numbers in words ("zero point six two five"), `H C F` and `L C M` with
  spaces, short sentences of different lengths.
- **Every video from 1.2 on starts like this:** the title with "Welcome to the Arithmetic series. Today, we are going
  to explain ...", then one short line about the last video ("In the last video, we learned... In this video,
  we..."). Never "Part two" or "Section two".
- Before a new topic, one short line leads to it ("Now, let's see the next idea: ..."). It is outside the short.
- **When a video uses something from an older one, say it** ("We learned to find it in the last video. For more
  explanation, go to video one point two.") **and show `self.see("LCM", "1.2")`**, a small sign in the top right. Add
  the same place to `[[videos.cards]]`: `posts/youtube.md` then lists the info cards (at most 5) that he adds by hand
  in YouTube Studio. The YouTube API can't add cards. One spoken mention per video is enough.
- The voice line before the subscription (rule 22) says that the answer comes in the next video ("...we need factors and primes,
  which we will see in the next video.").
- **Never say a result alone as its own sentence** ("...is five plus three. Eight."): it sounds unnatural.
  Join it: "which is eight", "which equals eight", "and we get eight", "that makes eight". Vary them.
  Fixed in sections 1 to 5. All 261 lines of sections 0 to 5 have v4 audio (27 December).
- **Sound like a teacher who explains, not like AI** (Farouk, 28 December 2026). Connect the sentences ("so", "because", "and this
  time"), and finish the thought: after "that can't be right", say why. No show-off endings ("Zoom again: here it is.", "We are
  finished."). In a proof, show every step on the screen, with a small number example.
- **Name a theorem at the moment it is used, as the reason ("..., because ... This is the fundamental theorem of arithmetic. We
  explained it in video one point two, so if it's not clear, go back and watch it.")**, never in a separate part after the
  explanation is finished. Something for a later series gets at most a small note on the screen.
- Speed: `tempo = 1.1` in `series.toml` (Farouk's choice) is applied on the computer, so changing it is free.

**Decision of 27 December 2026.** Farouk didn't like `eleven_multilingual_v2`. He will try his clone
`JS966ZyPlu5GtSZ6Xg1a` with `eleven_v4` on a few lines, then choose: ElevenLabs, or his own recordings.
After watching sections 1 and 2, he said the v4 clone is "perfect", with two changes: 1.1x speed, and no
bare results (see above). v4 audio goes in `voice-ai/eleven_v4/`; the old v2 audio stays in `voice-ai/`. The records there show it was made with Eddie, not with the clone as written below.

**Before that decision.** On 26 December all 211 lines of Arithmetic were generated with a quick clone of Farouk's own
voice (`eleven_multilingual_v2`, stability 0.5, similarity 0.75, speed 1.0). He liked it but said it sometimes
sounds like AI. He was going to compare it with ElevenLabs voices: Eddie `l7kNoIfnJKPg7779LI2t`, Wyatt
`FrS6cKLB1wg4WYgPa9GW` and Max `Gfpl8Yo74Is0W6cPUWWT`. A professional clone of his own voice was the other
option. **Ask him what he chose before generating any more voice.** Switching voice costs about 24,800
credits for the lines that exist now, so back up `voice-ai/` first.

## 4. Arithmetic

Files: `engineering-mathematics/01-Arithmetic/`. Helpers are in `scenes/arith.py`.

| Scene | Section | Lines | Status |
|---|---|---|---|
| 0 | Introduction: why we need arithmetic | s0_01 to s0_11 | video 1.0, approved, final made |
| 1 | Integers | s1_01 to s1_65 | video 1.1, approved, final made |
| 2 | Factors and primes | s2_01 to s2_47 | video 1.2, approved, final made |
| 3 | Fractions, ratios and percentages | s3_01 to s3_61 | video 1.3, approved, final made |
| 4 | Decimals | s4_01 to s4_66 (no s4_45) | video 1.4, approved, final made |
| 5 | Powers and roots | s5_01 to s5_48 | draft built before the plan, voiced; Farouk is reviewing it |
| 6 | Standard form and accuracy | | to do |
| 7 | Number systems | | to do |
| 8 | Summary and ending | | to do |

So far: 211 lines, 24,818 characters, about 32 minutes in the silent draft, 16 shorts. The full lesson should
be about 45 to 60 minutes and 42,000 characters.

### Agreed headlines for the rest

**5. Powers and roots.** Section 4 already ends with "What does repeated multiplication give?"
- The laws of powers
- Question: what can 2⁰ mean? Zero and negative powers, by following the pattern 2³, 2², 2¹, 2⁰, 2⁻¹
- Fractional powers, roots and surds, for example 8^(2/3) = 4
- Order of operations with powers
- Common mistake: 2³ × 2⁴ is not 4⁷
- Shorts: why we add the powers, why 2⁰ = 1, what a fractional power means
- Already said: s2_18 promises that section 5 explains powers, and section 4 introduced √2
- Ends with: how do we write 0.00000047 without counting zeros?

**6. Standard form and accuracy**
- Multiplying and dividing by powers of 10
- Standard form, and calculating with it
- Engineering form: kilo, mega, milli, micro (47,000 Ω = 47 kΩ)
- Estimating, checking a result, using a calculator correctly (not tied to one model), how many digits to trust
- Shorts: writing tiny numbers easily, how many digits to trust
- Ends with: why do we count with 10?

**7. Number systems**
- Place value in any base: 10, 2, 8, 12 and 16
- From any base to base 10
- From base 10 to any base, including decimal fractions
- The shortcut between binary, octal and hexadecimal
- Example: 156 = 10011100₂ = 234₈ = 9C₁₆
- Why 0.1 + 0.2 isn't exactly 0.3 in a computer
- Shorts: counting in binary, any number to binary, binary to hexadecimal in seconds

**8. Summary and ending**
- The complete mind map with the 7 key rules (`ArithmeticMap(done=7)`)
- "In the next video, we'll practise with exercises, and solve them step by step."
- "And in the next lesson after that: until now, we knew every number. But what if we don't know the number
  yet? That is where algebra begins."

Check that this covers everything in Stroud's Programme F.1.

### How the scenes are built
- One class per scene file: `class Name(Lesson, VoiceoverScene)`, with one method per topic.
- `self.wipe()` clears the screen between topics, `self.ask(...)` shows a question alone, `tex(...)` colours
  parts of a formula, and `node`, `link`, `hop`, `number_line`, `dot_grid` draw the common pictures.
- Inside a voice line, `run_time` and waits are fractions of `tracker.duration`, adding up to less than 1.
- End of section k: `m = ArithmeticMap(done=k-1)`, `m.light(k-1)`, then write `m.rules[k-1]`.
- For each new section, also update `[chapters]`, `key_points` and `[[shorts]]` in `episode.toml`, then run
  `make script SERIES=engmath EP=01`.
- Before showing a draft: check the maths with code, then look at frames of every topic for overlapping text,
  text touching the screen edges, and labels of different sizes.
- Don't change `common/*.py`: it makes finished videos re-render.

## 5. Small things still open

- Commit the `01-Arithmetic` folder, `GUIDE.md` and `docs/SERIES_PLAN.md` if they aren't in Git yet. Never commit PDFs,
  audio or `.env`.

## 6. Commands

```bash
make preview SERIES=engmath EP=01 V=1.1 OPEN=1   # one video, 480p, free
make map     SERIES=engmath EP=01 V=1.1          # its revision map, PNG for the students, free
make main    SERIES=engmath EP=01 V=1.1          # the approved video, 1080p60, free
make list
make scene   SERIES=engmath EP=01 S=5             # one scene, 480p, free
make preview SERIES=engmath EP=01 OPEN=1          # whole lesson, 480p, free
make tts     SERIES=engmath EP=01 DRY=1           # what would be generated, free
make tts     SERIES=engmath EP=01                 # COSTS CREDITS: ask first
make shorts  SERIES=engmath EP=01 DRAFT=1         # test the shorts, free
make video   SERIES=engmath EP=01                 # final, when the lesson is complete
```

## 7. Next steps

1. Check the state of the project: `git status`, `make list`, and that scenes 0 to 4 of Arithmetic exist.
2. Ask Farouk which voice he chose, and if he has corrections for sections 1 to 4.
3. Build section 5, then 6, 7 and 8, one at a time, with his approval after each.
4. Generate the missing voice, render the final video and shorts, and prepare the posts.
5. Build Ep02, the Arithmetic exercises. Then Ep03, Introduction to algebra.
