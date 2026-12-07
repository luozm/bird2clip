---
name: bird2clip
allowed-tools: Bash(sh */.claude/skills/bird2clip/scripts/*), Bash(open -R *), Bash(open *sheet*.jpg)
description: Make RedNote-ready clips from bird videos and RAW bursts — hold a perched bird tripod-still, follow a flying one smoothly, turn bursts into clips with RIFE in-between frames, slow motion, light grade, mute for in-app music, prove the result by measurement. Use when a birding or wildlife video or photo burst is to be edited, steadied, turned into a clip or posted, or a clip is headed for RedNote (Xiaohongshu, 小红书), and to remove (uninstall) Bird2Clip and all it installed. 拍鸟视频、连拍做成短片；卸载 Bird2Clip。
---

# Bird2Clip

Tools: `BC` = `${CLAUDE_SKILL_DIR}/scripts` (this skill's folder). Run each script as `sh BC/run.sh
SCRIPT.py` (never `python3`: without Apple's developer tools it pops up an installer), ffmpeg-skill's
tools only as `sh BC/run.sh fs.py TOOL` (they then use Bird2Clip's own ffmpeg). `--help` lists the
flags. One plain command with its full path (no `cd`, `&&`, `;` or variables in front), so the user's permission covers it.

Paths: `WORK` = the session scratchpad; `OUT` = `~/Movies/Bird2Clip/<YYYY-MM-DD>-<place>/`, one per outing (date and place from the source folder's name; else the day the check says it was shot, and no place).
Source folders are the photo library: read from them, write only to `WORK` and `OUT`. ffmpeg-skill's tools write beside their input without `-o`: always give it.

## Setup (Apple Silicon Mac)

`sh BC/setup.sh` checks and prints its plan, one line each; only its `ask:` is for the user. Say it
in their words, nothing added, and run its `next:` on their yes. `stop:` means this Mac can't run
Bird2Clip. Right after the skill is installed, and when the tools are in, go straight on to the
first-time message: the user never asks "what now?". To remove Bird2Clip: `--uninstall`, the same way.

## 1. Offer the menu first

Talk as [references/talk.md](references/talk.md) says (Chinese: [references/zh.md](references/zh.md)),
in the user's language and [terms.md](references/terms.md)'s words: no tool names; Finder（访达）. Every reply ends with what happens next or the
one thing to answer. Someone new: its "first time" message, which shows how to give you photos.
Before any work, say what this skill can do with what they gave and let them choose. What the
request leaves open goes into the settings menu (talk.md: what they must decide in the question dialog,
the rest numbered); what it already answers, don't ask again. Shape per clip: **4:3** for wide action
(flight, a landing, spread wings), **3:4** for an upright perched bird. Something it can't do: talk.md's "can't do".

- **A video**: hold a perched bird tripod-still, or follow a flying bird with a smooth virtual
  camera that keeps the whole bird in frame, or its body centred when the check offers it (follow on video is tested on burst frames only:
  say so); trim to a span; shape **4:3**, **3:4** or **9:16**, 1080 or **1440** on the short side
  when the crop holds that many real pixels; **2x slow motion** (RIFE: real frames kept,
  in-betweens made); gentle colour lift; **a dark bird opened up**; sound **muted** (default) or kept.
- **Bursts** (a folder of Sony, Canon or Nikon RAWs: `.ARW`, `.CR3`, `.NEF`): a list of the folder's
  bursts with time, frames, frame rate, missed frames, flying or perched, species; each chosen burst
  as **its own clip**, perched ones held still and smoothed to 30 fps with RIFE, flight ones followed
  (a real take-off is untested: say so), frames the camera missed remade with RIFE; **developed from
  the RAW** (default: AI denoise, a dark bird opened up) or the camera's own JPEG (quick); 2x slow
  motion; shape, size, colour lift.
- **Not offered**: joining bursts into one clip (seconds apart, so a cut jumps: the user arranges clips in RedNote); filling pauses over about 0.1 s in flight.

Name the species as `sh BC/run.sh names.py "English / Latin"` prints it (eBird's, never your own
translation; `--lang zh` if the user writes Chinese), for the user to confirm; its last line is a setting. Music goes in through the app's library.

## 2. Make each clip

The light way: one photo from each burst they want, a folder holding only those bursts, or a video.

1. **Bursts:** `sh BC/run.sh bursts.py list FOLDER --sheet WORK/bursts` (photos: `--with` their names,
   per folder; it makes the folder), one look at its sheet (two crops of the bird per burst):
   species, and flying, perched or mixed. A `develop:` line (the check's `Picture:`): those RAWs as camera
   JPEGs, the converter offered (talk.md). Canon RAWs: camera JPEGs (developing them is untested).
2. **Check first**, each clip: the command below with `--check` for `-o` (a video: neither `--flying`
   nor `--perched` until you have seen its sheet). Its sheet is the preview, on the progress page it opens:
   is this the bird they meant? `Ask first:` alone, before anything; its `Problems:` lead the menu, each with
   its choices; where the detector found no bird, look first. `Last time`, `Not carried over`, `Not offered`: talk.md. `Time:` is how long to say; `Check:` has the day shot. A `Bird point:` circle: show it, ask, then make.
3. **Each clip**, numbered in `OUT` in the order shot, one command (10-minute timeout): `sh BC/run.sh make.py SRC --flying -o OUT/<n>-<bird>-<what>.mp4 --work WORK/<n>` (`<bird>`: names.py's
   file name, once confirmed; `<what>`: flight, landing, perched...; a remake: the same `-o`, saved as -v2). It makes
   the folders, opens the session's one progress page if the check didn't, and notifies when done (Chinese: `--lang zh`;
   `--said "..."`: the settings as you told them, in their words, shown on the page).
   - SRC: the photo the user gave (it stands for its burst), the folder, or the video. `--perched`: held still (a 5 fps burst smoothed to 30 fps).
   - Every step that changes the look is a setting the user sees in the menu, with its
     default and how to turn it off (talk.md), never applied unsaid: `--jpeg` (camera JPEGs, no
     noise reduction) or `--denoise lighter|stronger`; `--lift 0.5|0` (dark bird, measured; one
     that isn't dark is left alone); `--saturation 1.15`, `--contrast` (default 1.12 with deeper
     blacks, none on a brightened bird) or `--colour off`; `--fill off` and `--slow 2` (neither offered,
     in a flight under 15 fps); `--smooth off`; `--judge off` (AI frames kept as made); `--frame body|pan|as-shot`
     (the check's choices); `--shape 3:4|9:16`; `--short 1080`; a video's
     `--sound`, `--keep-metadata` (place and time filmed) and `--from S --to S`. The report's `Settings:` line names each as applied.
4. It prints only the report and writes one sheet: whole frames, then the bird at the made frames
   where it moves fastest. Look at the sheet once: each made frame should read as a photo (the judge
   misses see-through wings). Open a frame at full size only where the sheet or a `flagged:` in the
   report points: `sh BC/run.sh fs.py look OUT/... --at T --width 1920 -o WORK/<n>/at_T.png` (T = frame / fps).
5. A failure prints one `error:` line: do what it says; read `WORK/<n>/make.log` only if it
   doesn't. No bird where a video's frame is set: the check's `--ref-time`, or `--bird X,Y` checked again so the user sees the circled point first; never a point of your own unasked.
6. As each clip finishes, before the next, tell the user as talk.md's "after each clip" does (where it
   is, shown in Finder; what was done; what to watch); after 3 clips, new material gets its "new
   conversation". A job that stopped partway (a usage limit): on "continue", only the clips not yet in `OUT`.

## 3. A whole card (the heavier way)

`sh BC/run.sh bursts.py list SRCFOLDER --sheet WORK/bursts`: look at every sheet and add species (your
read) and flying, perched or mixed to each line. Show the list, only the species asked for if one
was, and let the user pick; recommend from a look at the bird, never from the numbers alone. Then
section 2 per pick, with `--first` and `--last`.

## By hand

One step on its own, or what `make.py` does not do, only after talk.md's "can't do": [references/chain.md](references/chain.md), the same tools step by step.

## When something looks wrong, or the user wants to report

Read [references/lessons.md](references/lessons.md) when a step fails, a result surprises you,
or before changing a script: what was measured on real clips and why the scripts work as they do.
To report a camera or a problem, draft it for https://github.com/luozm/bird2clip/issues/new/choose:
version (the setup check's), camera, Mac, what was asked, what worked and didn't, the report lines; no file names, places or paths.
