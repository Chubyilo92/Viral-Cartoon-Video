# FRESH CHAT START: make JJ videos and CoupleIn quiz reels from zero

Read this first in any new chat. It covers the two video lines that are running in Dec 2026:

| Line | Brand / Metricool blogId | Where it posts | Builder |
|---|---|---|---|
| **A. JJ puppy videos (Dinkly format)** | JJ - Cute puppies / `7128333` | Instagram (@cuteloverpuppies) + TikTok, 10:00 and 18:00 UK | `make_note2.py`, `make_split.py` (+ `split_audio.py`) |
| **B. CoupleIn quiz reels (Lovelee format)** | coupleinapp / `7074518` | Instagram (@coupleinappp) + Facebook only. **Not TikTok.** 10:00 and 18:00 UK | `make_quiz.py` |

**Never mix them.** JJ videos only go on blogId 7128333, quiz reels only on 7074518. Before scheduling,
pull `getScheduledPosts` for both brands and check every caption belongs to that brand.

Deeper background (read when needed): `docs/DINKLY-FORMAT.md`, `docs/LOVELEE-FORMAT.md`, `docs/BRANDS.md`.

---

## 1. Setup (fresh session, ~3 minutes)

```bash
git clone https://github.com/Chubyilo92/Viral-Cartoon-Video /home/claude/src/Viral-Cartoon-Video
ln -sfn /home/claude/src/Viral-Cartoon-Video /home/claude/viral-cartoon-video   # scripts read REPO from here
mkdir -p /home/claude/jj && cp -r /home/claude/viral-cartoon-video/pipeline/* /home/claude/jj/
mkdir -p /home/claude/jj/out /home/claude/jj/work
pip install --break-system-packages kokoro-onnx soundfile numpy playwright pillow
mkdir -p /tmp/kk && cd /tmp/kk
curl -sSL -o kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sSL -o voices.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
mkdir -p ~/.fonts && cp /home/claude/viral-cartoon-video/fonts/* ~/.fonts/ && fc-cache -f
fc-list | grep -ci -E "inter|poppins"     # Inter + Poppins must exist (system fonts); if 0, install them
cd /home/claude/jj && python3 original_music.py   # writes music/original1-3.wav (copyright-free beds)
```
Chrome: the builders use headless Chrome at `/usr/bin/google-chrome` through Playwright.
If missing: `python3 -m playwright install chromium` and point `executable_path` at it.

Voices: free Kokoro only (never ElevenLabs or anything that spends credits). Narrator `am_michael` 0.95;
pup voices in `voices/voices.json` (boy `am_puck` pitched x1.36, girl `af_heart` x1.24).

---

## 2. Line A: JJ puppy videos (Dinkly format)

### What works (benchmark, check Metricool again before each batch)
- Best on IG: comic strip "you don't have to... / I know." (`dk_show_up`, ~1.2k views) and the
  "X / X WITH YOU" split screen (`dk_lazy_days` ~1.2k, 34 shares on the Tesco version).
- Most TikTok shares: the split screens (`dk_mondays`, `dk_sundays`, `dk_lazy_days`).
- Weekly ask from Chuby: 14 videos a week, alternating 1 spoken and 1 silent per day; show him first
  unless he says to schedule straight away. Score each JJ video out of 10 on REAL viral potential
  (needs a genuine twist), and report the scores.

### Three formats and their builders
| Format | Builder | Example specs |
|---|---|---|
| Note / caption beats (one line of text per scene) | `python3 make_note2.py <slug>` | `jj2_*`, `jj3_*`, `dk_*` |
| Comic strip (3 panels girl/boy + close-up Q&A + 2x2 recap) | `python3 make_note2.py <slug>` using `specs/_comic.py` | `jj4_you_remembered`, `jj4_new_me`, `jj4_wait_up`, `jj4_last_slice` |
| Split screen "X / X WITH YOU" + grid | `python3 make_split.py <slug>` then `python3 split_audio.py <slug>` | `jj4_*` splits, `dk_sundays`, `jj2_strangers_forever` |

- Always preview first: `python3 make_note2.py <slug> preview` / `python3 make_split.py <slug> preview`
  -> `work/<slug>/sheet.png` or `pv_N.png`. Look at every frame: no text over heads, nothing behind text.
- Spoken = the spec has `VO = [(start, end, who, text)]` with who `'n'` (narrator), `'boy'`, `'girl'`.
  `make_note2.py` and `split_audio.py` voice it, speed it up to x1.45 max to fit, and exit with
  `VO TOO LONG` if it can't fit. After rendering check `work/<slug>/vo.json`: any line at speed > 1.15
  sounds rushed, so shorten the words (keep bubble text and spoken text identical).
- Silent = no `VO`; the music bed (`BED = 1|2|3`) is baked in for TikTok, and on Instagram the song is
  attached in Metricool with `videoVolume: 0`.
- Splits: shared timing in `specs/_split4.py` (12 s, panels at 0 / 2.4 / 4.8 / 7.2, grid at 9.6).
  Panel helpers `meh()` (sad alone) and `happy2()` (both happy) are in `specs/_dkhalf.py`.
  Put a joke in the LAST panel (blanket thief, man flu, burnt toast): it drives tags.
- Output: `out/<slug-with-dashes>.mp4`, H.264 Main + AAC, exact target length (check with ffprobe).
- Remakes of Dinkly reels: match the source's exact length and exact hashtags; replace their
  product card at the end by holding the last scene. Probe tools for Instagram reels: `/home/claude/probe.js`
  style scan (see DINKLY-FORMAT.md). Never call Instagram's private API (blocked).

### Caption (every JJ post)
```
<short line + emoji>

<comment driver, different every post, e.g. "tag the blanket thief 👇">

—
btw, we've been making something for you and your person. it's called CoupleIn, a couples app for a little more time together. if you'd like to check it out, the link's in our bio 💛

<5 hashtags>
```

---

## 3. Line B: CoupleIn quiz reels (Lovelee format)

### What works (Instagram, 23 Nov - 7 Dec 2026)
- "can your bf pass this girlfriend quiz? pt 6" = **55 shares, 1,959 views**; next best 10 shares.
- The girlfriend-quiz series earned over half of all shares across the 30 reels.
- Everything with answer options (A-D rows, a/b pills) beat open questions (0-3 shares each).
- Formula: a test aimed at the partner with a pass mark ("send it to him. he needs at least 4/5"),
  multiple-choice answers, and ONE cheeky/funny option per question ("something embarrassing", "parking").

### Build
- Every video is one dict in `pipeline/specs/lovelee_data.py` (`V(n, slug, src, views, target, song, tags,
  theme, title, sub, items, caption, **kw)`). Videos 1-30 = remakes, 31-50 = originals (17 Dec).
- Themes: `beach` (gf/bf quiz, sign `'gf quiz'` / `'bf quiz'`, 4 options per question) and `flat`
  (would you rather / has to pick / who's more likely: 2 options, `numbered=True`, `colors`, `title_bg`).
- Always 5 questions, `target = 18.219` (beach) or `18.203` (flat).
- `python3 make_quiz.py <slug> preview` -> `work/<slug>/sheet.png`; then `python3 make_quiz.py <slug>`
  -> `out/couplein/<slug>.mp4` (silent).
- **Bake the music in** (the CoupleIn Instagram is not a Business account linked to a Page, so Metricool
  cannot attach a song there):
```bash
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/couplein/$S.mp4); FO=$(python3 -c "print(round($T-1.2,3))")
ffmpeg -y -i out/couplein/$S.mp4 -i music/original$B.wav -filter_complex "[1:a]atrim=0:$T,asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st=$FO:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=8[a]" \
  -map 0:v -map "[a]" -c:v libx264 -profile:v main -pix_fmt yuv420p -crf 18 -preset veryfast -c:a aac -b:a 160k -movflags +faststart -t $T out/couplein-sound/$S.mp4
```
- Caption = the spec's `caption` field (line + `more questions for you two on CoupleIn, free on the app store 💕` + hashtags).
- The App Store end card uses the FULL CoupleIn logo (`assets/couplein_icon.png`), never hearts alone.

---

## 4. Publish

1. Push the mp4s to the **`videos` branch** of this repo (not main): `videos/jj-weekN/` or
   `videos/couplein-weekN/`. Use a worktree so main isn't touched:
   `git fetch origin +refs/heads/videos:refs/remotes/origin/videos && git worktree add -f -B videos /tmp/wt refs/remotes/origin/videos`.
2. Metricool media URL: `https://raw.githubusercontent.com/Chubyilo92/Viral-Cartoon-Video/videos/videos/<folder>/<file>.mp4`
   (check it returns 200 with curl first).
3. Schedule with `createScheduledPost` (one network per post is simplest):
   - **JJ Instagram** (7128333): `instagramData: {type: REEL, showReelOnFeed: true}`; silent videos add
     `audioConfiguration: {audioId: "<numeric id>", videoVolume: 0}`. A search term only works if it
     matches exactly one catalog track, otherwise the error lists candidates: retry with the numeric id.
     Big-label songs (Mariah, Maroon 5 originals) are often missing; ids that resolved before:
     Found My Forever 920060245266997, I Like Sundays 383149762609509, Love Is Like The Wind 1418770625449048,
     Beautiful You Are (Instr.) 526825256283644, Mia and Sebastian's Theme 410563501538313,
     Stuff We Did (Up) 29116820187945868, The Good Life 1239436176785052, Christmas Kiss 603424807682677,
     She Will Be Loved 169240488634629.
   - **JJ TikTok** (7128333): 5 minutes after Instagram (10:05 / 18:05). `tiktokData` needs a `title`
     (it fails without one). No "Your brand" label on JJ.
   - **CoupleIn quiz reels** (7074518): Instagram `{type: REEL}` (no audioConfiguration) + Facebook
     `facebookData: {type: REEL}`, same times. Not TikTok.
4. Verify: `getScheduledPosts` per brand, count per day/network, no duplicate slots, no cross-brand posts.

## 5. Where things are
- Video files: branch `videos`, folders `videos/jj-week3/` (16-22 Dec), `jj-week4/` (23-29 Dec),
  `jj-week5/` (30 Dec - 5 Jan originals), `couplein-week2/` (quiz 31-50, 18-27 Dec).
- Specs for those batches: `pipeline/specs/` (main) and `specs-jj/` (videos branch copy).
- Week-1 analytics method: Metricool `getAnalyticsDataByMetrics` with IGRE02, IGRE03, IGRE06, IGRE23 (views),
  IGRE21 (shares), IGRE12 (saves), IGRE10 (likes), IGRE27 (retention). Rank by shares.
