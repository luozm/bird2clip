---
name: bird2clip
allowed-tools: Bash(sh */.claude/skills/bird2clip/scripts/*), Bash(open -R *), Bash(open *sheet*.jpg)
description: Make RedNote-ready clips from bird videos and RAW bursts — hold a perched bird tripod-still, follow a flying one smoothly, turn bursts into clips with RIFE in-between frames, slow motion, light grade, mute for in-app music, prove the result by measurement. Use when a birding or wildlife video or photo burst is to be edited, steadied, turned into a clip or posted, or a clip is headed for RedNote (Xiaohongshu, 小红书), and to remove (uninstall) Bird2Clip and all it installed. 拍鸟视频、连拍做成短视频。卸载 Bird2Clip。
---

# Bird2Clip

Tools: `BC` = `${CLAUDE_SKILL_DIR}/scripts` (this skill's folder). Run each script as `sh BC/run.sh
SCRIPT.py` (never `python3`: without Apple's developer tools it pops up an installer), ffmpeg-skill's
tools only as `sh BC/run.sh fs.py TOOL` (they then use Bird2Clip's own ffmpeg). `--help` lists the
flags. One plain command with its full path (no `cd`, `&&`, `;` or variables in front), so the user's permission covers it.
Its tools run unasked only in a turn this skill was loaded in: in each later turn (the page woke you, or the user
wrote), load it again (the Skill tool, bird2clip) before your first command, so no question waits in the chat.

Paths: `WORK` = the session scratchpad; `OUT` = `~/Movies/Bird2Clip/<YYYY-MM-DD>-<place>/`, one per outing (date and place from the source folder's name; else the day the check says it was shot, and no place).
Source folders are the photo library: read from them, write only to `WORK` and `OUT`. ffmpeg-skill's tools write beside their input without `-o`: always give it.

## Setup (Apple Silicon Mac)

`sh BC/setup.sh`, right after the skill is installed, checks and prints its plan, one line each; only its `ask:`
is for the user: say it in their words, nothing added, and run its `next:` on their yes. `stop:` means this Mac
can't run Bird2Clip. When the tools are in, its `say-` lines in the user's language are the first-time message:
say them word for word, unasked. To remove Bird2Clip: `--uninstall`, the same way. In each conversation, before
its first check: `--update`, the same way (talk.md, Updates), its `not now:` on a no; after `--update --yes`, load
this skill again (it changed) before going on.

## 1. Say what it can do

Talk as [references/talk.md](references/talk.md) says (Chinese: [references/zh.md](references/zh.md)), in the
user's language and [terms.md](references/terms.md)'s words: no tool names; Finder（访达）. Every reply ends with
what happens next or the one thing to answer. Someone new: [first-time.md](references/first-time.md). Before any
work, say what this skill can do with what they gave. Every choice is made on the page (section 2), each setting
with its default; what the request already answers, set it there, don't ask again; nothing is confirmed in the chat. Shape per clip: **4:3** for wide action (flight, a landing, spread wings),
**3:4** for an upright perched bird. Something it can't do: talk.md's "can't do".

- **A video**: hold a perched bird tripod-still, or follow a flying bird with a smooth virtual camera that keeps
  the whole bird in frame, or its body centred when the check offers it (follow on video is tested on burst frames
  only: say so); trim to a span; shape **4:3**, **3:4** or **9:16**, 1080 or **1440** on the short side when the
  crop holds that many real pixels; **2x slow motion** (RIFE: real frames kept, in-betweens made); gentle colour
  lift; **a dark bird opened up**; sound **muted** (default) or kept.
- **Bursts** (a folder of Sony, Canon or Nikon RAWs: `.ARW`, `.CR3`, `.NEF`): a list of the folder's bursts with
  time, frames, frame rate, missed frames, flying or perched, species; each chosen burst as **its own clip**,
  perched ones held still and smoothed to 30 fps with RIFE, flight ones followed (a real take-off is untested: say
  so), frames the camera missed remade with RIFE; the camera's own JPEGs where the check finds them clean and the
  bird needing little lift, else **developed from the RAW** (AI denoise, a dark bird opened up); 2x slow motion; shape, size, colour lift.
- **Not offered**: joining bursts into one clip (seconds apart, so a cut jumps: the user arranges clips in RedNote); filling pauses over about 0.1 s in flight.

Name the species as `sh BC/run.sh names.py "English / Latin"` prints it (eBird's, never your own
translation; `--lang zh` if the user writes Chinese); the page shows it, and the user changes it there. Its last line is a setting. Music goes in through the app's library.

## 2. Make each clip

The light way: one photo from each burst they want, a folder holding only those bursts, or a video.

1. **Bursts:** `sh BC/run.sh bursts.py list FOLDER --sheet WORK/bursts` (photos: `--with` their names, per folder;
   it makes the folder), one look at its sheet (two crops of the bird per burst): species, and flying, perched or
   mixed. A `develop:` line (the check's `Picture:`): those RAWs as camera JPEGs, the converter offered (talk.md).
   Canon RAWs: camera JPEGs (developing them is untested).
2. **Check first**, each clip: `sh BC/run.sh make.py SRC --check --work WORK/<n>` (SRC: the photo given, standing for
   its burst, the folder, or the video; a burst `--flying` or `--perched` from your look, a video neither; Chinese
   `--lang zh`). It opens the page, one per conversation (closed since: `bench.py open WORK`); an `error:` that it can't:
   talk.md's "on the page", no way round it. Look at its sheet once: the bird they meant? Where the detector found
   none, is it really gone? `Check:` has the day shot.
3. **Put it on the page**, numbered in `OUT` in the order shot: `sh BC/run.sh bench.py offer WORK/<n> -o OUT/<n>-<bird>-<what>.mp4 --flying --bird-name "<name>" --ai "<your model's name>"`
   (`<bird>`: names.py's file name; `<what>`: flight, landing, perched...; `--gone start,end` where you looked and
   the bird isn't there; `--cannot smooth "why"` as the check's `AI frames` line says; `KEY=VALUE` for what the user
   already asked, as `shape=3:4 slow=2`). It prints the card
   as the page shows it, every change to the look a setting with its default, never applied unsaid. If its `Wait:`
   says none is running, `sh BC/run.sh bench.py wait WORK` **in the background** (it returns when you must act).
   Then talk.md's "on the page" message: nothing asked.
4. **In the chat**, words; on the page, choices. A request: `sh BC/run.sh bench.py set WORK/<n> KEY=VALUE` (the page
   shows it; to choose photos, `bench.py look WORK/<n> --photos 17-30`), then one line saying what changed, in their
   words; unclear, one question with choices; not a setting, talk.md's "can't do" (a one-off made by hand:
   `bench.py adopt WORK/<n> FILE "how"`). "OK" or "stop" said anyway: `bench.py start` or `cancel` (never invite it).
   "These", "this one": `bench.py marks WORK` first (the photos they marked on the page); say which you used.
   Never make.py yourself for a clip on the page. The user clicks on the bird there; never a point of your own.
5. **When wait returns**, act on each line, then wait again in the background (after a clip, with your words for
   its card: `sh BC/run.sh bench.py wait WORK --told <n> "..."`):
   - `done`, with the report: look at its sheet once: each made frame should read as a photo (the judge misses
     see-through wings); one that doesn't, as `Made frames:` says. Full size only where the sheet or a `flagged:` points:
     `sh BC/run.sh fs.py look OUT/... --at T --width 1920 -o WORK/<n>/at_T.png` (T = frame / fps). Tell the user as
     talk.md's "after each clip" does (the page has shown it in Finder).
   - `stopped`, with an `error:` line: do what it says; read `WORK/<n>/make.log` only if it doesn't.
   - `asked`: what the user asked on the page (why, suggestions, the converter): answer on the page, as the line
     says: `bench.py note WORK/<n> "..." --problem I` for why, `bench.py suggest WORK/<n> KEY=VALUE "why"` for a
     change worth making (at most 3, each from what you saw; the user takes it or not, never you); one line in the chat.
6. After 3 clips, new material gets talk.md's "new conversation"; after a stop (a usage limit), on "continue", only
   the clips not yet in `OUT`.

## 3. A whole card (the heavier way)

`sh BC/run.sh bursts.py list SRCFOLDER --sheet WORK/bursts`: look at every sheet and add species (your
read) and flying, perched or mixed to each line. Show the list, only the species asked for if one
was, and let the user pick; recommend from a look at the bird, never from the numbers alone. Then
section 2 per pick, with `--first` and `--last`: each a clip on the page, made one after another.

## By hand

One step on its own, or what `make.py` does not do, only after talk.md's "can't do": [references/chain.md](references/chain.md), the same tools step by step.

## When something looks wrong, or the user wants to report

Read [references/lessons.md](references/lessons.md) when a step fails, a result surprises you,
or before changing a script: what was measured on real clips and why the scripts work as they do.
To report a camera or a problem, draft it for https://github.com/luozm/bird2clip/issues/new/choose:
version (the setup check's), camera, Mac, what was asked, what worked and didn't, the report lines; no file names, places or paths.
