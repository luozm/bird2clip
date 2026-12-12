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
     release's bundle. Main is the default branch again (DECISIONS.md); the `release` branch is
     deleted, after the outside test.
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
     time into SKILL.md, talk.md and zh.md keeping the examples; lessons.md to `dev/`. (Done: the
     agent runs ffmpeg-skill only through `run.sh fs.py`.)
   - Decide: talk.md and zh.md are almost line for line; rules once and zh.md only the Chinese words
     and examples? One small side-by-side test on a Chinese session.
   - A second of real footage per camera, location on (TEST-MATERIAL.md, Camera files), and a
     script that reruns the real reference clips before a release and compares the reports.
3. **Install with no password and no Homebrew.** Built: `setup.sh` with `scripts/tools.txt`, tools
   in Bird2Clip's own folder, every script through `run.sh` (DECISIONS.md; TRIALS.md). ~~A fresh
   account from the install message on, uv downloaded on a Mac with none, a RAW developed with our
   ExifTool~~ done in v0.3.0 (TRIALS.md). What that run and a PATH trace found:
   - ~~uv runs `python3` and `install_name_tool`, which pop up Apple's developer-tools installer on
     a Mac without them~~ done: a pinned Python given to uv, its downloads and builds off; its
     packages in Bird2Clip's folder, which `setup.sh --uninstall` removes whole;
   - ~~the ask points at an Allow prompt that may never come~~ done: it asks, with size and folder,
     `next:` runs on the yes, and nothing else is said;
   - ~~install.txt sends Claude to SKILL.md's Setup, so it misses the paths above it~~ done: from the top;
   - ~~Adobe DNG Converter, said at setup though found, by camera name, with no steps~~ done: setup's
     `ready:` names it; the burst list says when a camera's RAWs need it, the proposal offers it;
   - ~~the denoiser's 58 MB still comes by itself on first use, outside tools.txt and its sizes~~
     done: a line in tools.txt; after setup, every script runs offline (TRIALS.md).
4. **Review the READMEs, on their own.** They are meant for developers now (DECISIONS.md), but they
   still read as the photographer's page (getting started, settings, what is tested, limits, timings)
   and say nothing a developer needs that the repo doesn't show at once: how it is laid out, the
   self-test and the commit hook, how a release is made, where decisions and trials live. The notice
   at the top, "Using Bird2Clip? Start at the guide", is a quote under the title that a photographer
   landing there does not notice. Before rewriting, settle who arrives and what each needs first:
   - a photographer: the guide links here for "what's coming, and help us test your camera" and for
     the details and source;
   - the agent installing (the READMEs' agent note) and the photographer's agent, which opened the
     installed README to answer which cameras are tested (TRIALS.md, the outside test);
   - a developer.
   What a photographer needs and the guide lacks (what is tested, limits, which model) moves into
   the guide or references/; then the READMEs can leave the install bundle (`.gitattributes`).
5. **What the outside test asks for** (TRIALS.md: v0.2.0's outside tester, and v0.3.0 from a fresh
   account; decided with the owner 2026-12-06): an editing tool that keeps the photographer in
   control, not a chat. Choices and reasons: DECISIONS.md. Built, each proven by the self-test and
   the runs in TRIALS.md: the check before making (`make.py --check`) and its findings first in the
   settings; what a problem offers (`--frame body|pan|as-shot`, the burst's ends left out with
   `--first`/`--last`, skipped frames left as shot in a flight under 15 fps); "bird whole" that no
   longer counts a bird the photo cuts; the outline's centre followed; a point given by hand circled,
   asked about and named in the report; the settings as Claude Code's question dialog with the
   user's last choices; three messages per clip; one progress page per conversation, saying what the
   chat said and waiting with it; one preview per clip; folders and versions; one way to start (/bird2clip, once per conversation);
   what Bird2Clip can't do. Left:
   - **The camera's pan on moving water or a flock** cannot be measured: `--frame pan` falls back to
     as shot and says so (TRIALS.md). Needs a measure that leaves out every bird and the water.
   - **Real material:** a flight that crosses much of the photo, but less than the osprey, for
     `--frame body`; a real take-off (the landing played backward held the whole bird throughout).
   - LAUNCH.md: the next tester is asked about the settings and the bird's name.
   - ~~**From v0.4.0's fresh-account test**~~ done (TRIALS.md, DECISIONS.md): the progress page
     updates in place and goes on to the next clip; the preview is on it; what the user must decide
     in the question dialog, the rest numbered; the first-time message says to send the files there;
     a low frame rate or a bird cut in the middle asked first; no slow motion under 15 fps in flight,
     nor carried over; "画面跟随鸟".
6. **Launch:** the steps in [LAUNCH.md](LAUNCH.md) (v0.1.0 tagged).
7. **The page as the workbench** (v0.5.0): designed with the owner 2026-12-07, every open question
   decided with them the same day (DECISIONS.md), built (`bench.py`, `bench.html`), self-tested (41-63)
   and run on real material (TRIALS.md). The fresh-account test ran on 2026-12-11 (no permission
   question; what it found is being fixed: TRIALS.md). Left before the release: those fixes run on real
   material, the untested steps (stop mid-make, a click on the owl, the sanderlings' shake question, a
   page closed and opened again) run here, a short re-test of what changed by the owner, then the
   release from this session. After v0.5.0: marks on the made clip too, where an AI frame went
   wrong, and a button that puts the camera's frame back there (DECISIONS.md, photos marked); how big the bird is in the frame, shown under each camera
   choice, so "bigger" is seen before choosing; develop only the part of each photo the clip uses (a
   9:16 clip uses about a third: the denoise 1.32 s a photo to 0.37 s), which a changed frame or shape
   must then develop again; a bird the detector can't see followed from a box dragged round it, with a
   tracker of its own, if a click that finds no bird turns out common. Later: drag
   the frame itself (where a tripod frame sits, a bird on a third); click which bird to follow in a
   flock's video before the check has seen it; a video's frame drawn exactly, as a burst's is; a
   video's start and end finer than the check's moments; a whole card set up on the page at once.
8. **Usable bursts of the same moment.** For one bird at about the same time: which bursts can be
   used, and where they join across missed frames or a change of speed.
9. **Pick grid.** The burst sheet as moving previews: tick bursts, fix a species.
10. **More ways to run it.** Claude's free plan as a plugin, and other agent apps besides Claude Code.
   Needs: what each can run locally (the chain needs the Mac's GPU and the photo folders), how a
   skill or plugin is installed there, and the permission and progress-page flow in each.
11. **More cameras and brands.** Fujifilm, OM System, Panasonic and others. The Fuji and OM samples
   carried no sub-second time (TRIALS.md), so their bursts must be found another way (file order and a time step,
   or the maker notes); developing needs each RAW read (LibRaw or Adobe DNG Converter). Also Canon
   development, upright bursts, phone video, JPEG and HEIF bursts.
12. **Test on an Intel Mac** (and keep the clean-Mac test in LAUNCH.md current). "Works with today"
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
