# Roadmap

## Before publishing

1. ~~**Standalone.**~~ Done for Sony, Canon and Nikon RAWs.
2. ~~**Copy in ffmpeg-skill.**~~ Done: `vendor/ffmpeg-skill`.
3. ~~**Setup step.**~~ Done in SKILL.md; Apple Silicon Macs; the user installs Homebrew if missing.
4. ~~**Destinations.**~~ Done: one file per clip; 4:3 for wide action, 3:4 for a perched bird, 9:16 if asked.
5. ~~**Chinese or English.**~~ Done: the user's language; `references/zh.md` has the Chinese wording.
6. **Any camera:** vertical frames, JPEG/HEIF bursts, log and HDR video, phone video, 1080p sources.
7. ~~**Self-test.**~~ Done: `uv run scripts/selftest.py` (lock).
8. ~~**Publish.**~~ Done: personal details scrubbed, README, the guide on GitHub Pages and linked to
   the repo; AGPL-3.0, third parties in `THIRD_PARTY_NOTICES.md`.
9. **Trials on other photographers' material**, logged in [TRIALS.md](TRIALS.md); follow on real flight video.
10. ~~**Guide page.**~~ Done: `assets/guide/index.html`, opened for a new user.
11. ~~**Name and front page.**~~ Done: Bird2Clip in both languages; the guide redesigned for a
    photographer who knows Claude but not code (light, two before/after tiles, a slider for the RAW);
    a short README in English and Chinese; development notes moved to `dev/`.

## Next

1. ~~**One command per clip, and a lighter flow (fewer tokens).**~~ Done: `scripts/make.py`, the
   steps by hand moved to `references/chain.md`; one landing job 34 model calls and 9 images → 10 and 4
   (TRIALS.md); in v0.2.0. Still to do: the clean-Mac test on this version. Pro users must not hit their
   usage limit mid-job. Each step is one model call that re-reads the whole conversation, and every
   image Claude looks at stays in it. Today a burst clip takes about 12-15 calls and 5-8 images
   (an estimate: measure it first with `dev/tokens.py`).
   - **`scripts/make.py`**: one burst folder, or one video, to one finished clip in `OUT`. It runs
     what SKILL.md sections 4-5 do today, with today's defaults and choices as flags (shape, size,
     slow motion, camera JPEG instead of developing, sound kept, dark-bird lift; lock for a perched
     burst, follow for flight). Logs go to a file in `WORK`; on failure it exits with a one-line
     reason, and only then does Claude read the log.
   - **It prints only the report** (the `Done/Steps/Check/Look/Notes` lines) and writes **one
     sheet**, at most 1568 px on the long side: a row of small whole frames, then crops of the
     bird (about 400 px) at the made frames where it moves fastest, labelled real or made. One look
     per clip, with more detail on the bird than today's whole frames (Claude shrinks any image to
     about 1568 px, so a small bird in a 4K frame arrives at about 150 px). Claude opens a frame
     at full size only when the sheet or the report flags it.
   - **SKILL.md flow:** the user gives a folder holding only the bursts they want (or one burst, or
     a video). One proposal message, then `make.py` per burst, one look at each sheet, the report.
     Reviewing a whole card (`bursts.py list`, sheets, species) stays as the heavier option.
     SKILL.md stays at about 100 lines (sections 4-5 shrink); `references/zh.md` matches.
   - **Unchanged:** real frames untouched, every made frame judged, writes only to `WORK` and
     `OUT`, nothing beside a source, the self-test passing.
   - **Prove it** on real material (TEST-MATERIAL.md): a flight burst with missed frames, a perched
     burst at 5 fps, a dark bird, 2x slow motion, a handheld video. Same frames and the same check
     results as today's chain. Measure one burst job the old way and the new way with
     `dev/tokens.py`; log in TRIALS.md, numbers in lessons.md, the choice in DECISIONS.md.
   - Then the clean-Mac test in LAUNCH.md runs on this version.
   - ~~Release, check VERSION~~ Done: v0.2.0 downloads with `version: v0.2.0`, from the latest
     release's bundle. Main is the default branch again (DECISIONS.md). Delete the `release` branch
     once the outside tester is done: the copy installed from it updates through it until then.
   - The READMEs are for developers now: move what a photographer needs and the guide lacks (what
     is tested, limits, which model) into the guide, and keep the READMEs to developers' matters.
   - A panned shot (a flock, the camera moving along it) slips the lock, and the error offers
     another reference time or span, not following, which worked (TRIALS.md).
2. **Tests and docs in step** (DECISIONS.md, Tests and docs). In this order:
   - ~~Fix what was found~~ Done in v0.2.0: a source video's location tag reached the finished clip (now
     `finish.py`); SKILL.md's full-size frame had no `-o`, so the image landed in `OUT` (checkdocs.py
     now finds any); a video with no sound was reported as "a burst or slow motion has none". Each
     has a self-test on a made-up video. Still to do: the cameras' own location (Camera files).
   - The self-test grows: one made-up run of `make.py` with the user's needs checked on its result
     (source untouched, writes only to `WORK` and `OUT`, no overwrite, muted by default, `--sound`
     kept, every setting named and "off" when off, one `error:` line, 1440 falling back to 1080),
     the progress page's English and Chinese matching, the commands the docs show run. Skipped,
     with a word, where the detector is not installed; its name says it does not cover the picture.
     And a made-up burst (a few small JPEGs with sub-second times): today no test runs the burst
     path at all, so a change to it is proven only on real material.
   - The commit hook and CI (`dev/hooks`, `.github/workflows/check.yml`: the self-test, and
     `dev/checkdocs.py`, which now finds copies between docs and changed lines in TRIALS.md) grow to
     check: names in the docs exist in the code; talk.md and zh.md, and the two READMEs, changed
     together; a code change with no user-doc change says why in the commit message; SKILL.md's
     length; no photo file names or paths.
   - Docs: timings out (the code gives a long job's estimate before it starts, the setup check sums
     what this Mac must download, Homebrew gets what "done" looks like); each number once, in the
     code; the copies counted in checkdocs.py's KNOWN removed; the talk rules that must hold every
     time into SKILL.md, talk.md and zh.md keeping the examples; lessons.md to `dev/`; a full-size
     frame through Bird2Clip's own script, so the agent never calls ffmpeg-skill directly.
   - Decide: talk.md and zh.md are almost line for line; rules once and zh.md only the Chinese words
     and examples? One small side-by-side test on a Chinese session.
   - A second of real footage per camera, location on (TEST-MATERIAL.md, Camera files), and a
     script that reruns the real reference clips before a release and compares the reports.
3. **Install with no password and no Homebrew.** The outside tester's install (TRIALS.md) stalled on
   a Homebrew another account owned, and every password asked during setup is one we don't want.
   - Everything into `~/.local/share/bird2clip`, pinned and checked like RIFE: uv's own binary,
     Python through uv (every script run with `uv run`, so the system's python3 and its developer-tools
     prompt never come up), ExifTool's archive on the system's perl, and a static ffmpeg and ffprobe.
     Candidate: Martin Riedl's build server, release 9.1 for Apple Silicon: SHA256 published and
     matched, signed (Developer ID), links only macOS frameworks, configured with libx264 and
     freetype; whether it runs and draws text here is not yet tried.
   - One script, `setup.sh`: on its own it only checks and prints a fixed-form plan (ready,
     to install with sizes, what only the user can do, the one question); `--install` downloads
     what is missing after the yes. It replaces setupcheck.sh, most of setup.md and talk.md's
     Terminal steps; the guide's copy box runs the download and the check in one line.
   - The only password left: Adobe DNG Converter, optional, for developing Sony A7 V or Nikon Z50 II
     RAWs; camera JPEGs need none. The offer to add permission rules goes.
   - Our scripts put our tools first on their PATH; the agent stops calling ffmpeg-skill directly.
   - A self-test group on made-up downloads; then a fresh account with no Homebrew, start to clip.
4. **Launch:** the steps in [LAUNCH.md](LAUNCH.md) (v0.1.0 tagged).
5. **Set and review page.** Each clip's settings (shape, slow motion, developed or JPEG) set on one
   page before the work, and the finished clips side by side afterwards, each kept or redone.
   Copy one line back to Claude; the chat way stays. Builds on `make.py`.
6. **Usable bursts of the same moment.** For one bird at about the same time: which bursts can be
   used, and where they join across missed frames or a change of speed.
7. **Pick grid.** The burst sheet as moving previews: tick bursts, fix a species.
8. **More ways to run it.** Claude's free plan as a plugin, and other agent apps besides Claude Code.
   Needs: what each can run locally (the chain needs the Mac's GPU and the photo folders), how a
   skill or plugin is installed there, and the permission and progress-page flow in each.
9. **More cameras and brands.** Fujifilm, OM System, Panasonic and others. The Fuji and OM samples
   carried no sub-second time (TRIALS.md), so their bursts must be found another way (file order and a time step,
   or the maker notes); developing needs each RAW read (LibRaw or Adobe DNG Converter). Also Canon
   development, upright bursts, phone video, JPEG and HEIF bursts.
10. **Test on an Intel Mac** (and keep the clean-Mac test in LAUNCH.md current). "Works with today"
   says Apple Silicon until then.

## Later

- **Compare denoisers** on the Lightroom-edited frame: RawNIND (now), greycard-denoise-raw, MMNet;
  fine feather lines at 1:1, background noise, time, shimmer over a clip.
- **RAW development: next.** Canon R8 untested (network drive dropped out); vertical frames; other
  colour patterns than RGGB; a quicker preview of one frame before a whole burst.
- **The judge misses see-through wings** (RIFE blending a wing the same way forward and backward):
  held 9 of 19 broken frames. A second measure for blends, or a better in-between model.
- **Windows.** RIFE and the detector both have Windows builds; paths and GPU need work.
- **Cowork mode.** Today it runs commands in a Linux VM without the Mac's GPU and reads only
  connected folders, so the chain would not run there. Revisit if that changes.
- **From ffmpeg-skill:**
  - speed ramp: slow only the take-off or the catch;
  - freeze frame on the peak moment;
  - straighten a tilted horizon;
  - denoise for dawn and dusk footage;
  - keep the bird's song and cut wind noise;
  - a watermark or name card;
  - blur people or number plates;
  - a GIF preview.
