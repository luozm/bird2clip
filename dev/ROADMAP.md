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
   - the denoiser's 58 MB still comes by itself on first use, outside tools.txt and its sizes.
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
   account; decided with the owner 2026-12-06). Bird2Clip should work like a video editing tool that keeps the photographer in
   control, not like a chat. Before building, the choices go into DECISIONS.md, first the defaults
   that can cut a wing tip or drop photos.
   - **Check before making.** Before the settings, one quick pass with no developing (the camera's
     embedded JPEGs, small frames) finds: a flight burst under 15 fps (choppy; flight gets no AI
     fill; "these may work better as stills"); from one search for the bird in every frame, the bird
     cut by the photo's edge, the bird crossing more of the photo than the window can follow, frames
     with no bird (a video sampled through its length), spread wings wider than the window; a flock
     or a panning camera; whether 1440 leaves the lock room (it fell to 1080 unasked); a bird the
     detector misses (a small owl). A video is looked at by one command, as bursts.py list --sheet
     does for bursts: frames through its length with their times and whether a bird was found, its
     frame grab right for limited-range video (Claude's own grab failed on one). The same pass estimates the time step
     by step, tuned by this Mac's own times from earlier runs; the docs give no timings. Problems
     found: stop and show them with the settings. None found and the request says what it wants:
     "checked, nothing found", and go. None found and nothing asked: stop at the settings.
   - **What a problem offers.** The bird runs too far: by default a smaller window that holds the
     body steady (as large as keeps the body in the middle), saying first about how many frames lose
     a wing tip; or the whole bird, moving. A cut or missing bird at the start or end of a burst:
     drop those photos (start and end only, never the middle); in the middle: go on and say where.
     A perched video the bird leaves: keep the part with the bird; or all of it; or follow. A flock
     or a panning camera: by default the camera's own pan smoothed (shake out, pan kept, a little
     cropped); or as shot; or follow one bird. Under 15 fps in flight: as shot, or not at all. The
     report's "bird whole" no longer counts a bird cut short by the photo's edge. A bird the
     detector misses: the point Claude would use, marked on the frame, shown with the settings; that
     point, another, or stop. Today make.py's stop and SKILL.md tell Claude to give `--bird` itself,
     and it remade without a word: both change, the report says the point was given by hand, and a
     made-up clip with no bird proves the stop asks.
   - **Follow the body or the whole box?** Measure first, on the osprey and the landing, how far each
     centre jumps from frame to frame; change only if the body is clearly steadier and the landing
     no worse.
   - **Take-off**, never run: a made-up burst in the self-test (a long perched start, then spread
     wings: the whole bird in every frame), and the landing clip played backward to watch the
     window move ahead of the bird. Until a real one is run, say take-offs are untested.
   - **Settings as a menu:** Claude Code's question dialog, titled "Bird2Clip · settings for this
     clip": the bird as names.py names it, to confirm (built: eBird's names, DECISIONS.md); problems first, then the two or three settings most likely changed, the rest listed as
     defaults. Several bursts at once: shared settings asked once, a burst with a problem on its own.
     Where the dialog does not show, a numbered table. Settings the user changed are kept on the Mac
     and offered next time as "your last choice".
   - **Three messages per clip, always alike:** settings; start (about how long, a notification when
     done); result (the file, where it is in Finder's words with the folder opened, what was done,
     what to watch).
   - **The progress page stays,** the start of the set and review page (7): one page per conversation,
     each clip added to it, never a new tab (each job opened one, the old ones left open). It shows the
     three messages from the file make.py writes the report from, so page and chat say the same;
     while Claude waits for an answer, the page says to answer in the chat.
   - **One preview per clip,** cropped to what it shows, opened with a line on what it is, and the
     user asked to look and confirm it is the bird they meant.
   - **Folders and versions:** clips go to Movies/Bird2Clip; a remake keeps its number and adds -v2,
     -v3; nothing is overwritten.
   - **No command needed,** said after install and after each clip. Install in one conversation,
     clips in a new one. After 3 clips, when new material comes, offer once to start a new
     conversation ("use Bird2Clip to make a clip", then drag the files in).
   - **What Bird2Clip cannot do:** say so, say exactly how Claude would do it by hand and that the
     checks will not run; only on a yes; the file marked unchecked; offer to report the need.
   - **Still open, tests first:** does the desktop app show the question dialog? Before the docs give
     the new-conversation line, try a new conversation with a photo alone and with that sentence.
   - Prove: made-up clips for each check and for dropping photos (the self-test has no burst yet);
     the osprey, the landing and both flock clips for the window; LAUNCH.md asks the next tester
     about the settings.
6. **Launch:** the steps in [LAUNCH.md](LAUNCH.md) (v0.1.0 tagged).
7. **Set and review page.** Each clip's settings (shape, slow motion, developed or JPEG) set on one
   page before the work, and the finished clips side by side afterwards, each kept or redone.
   Copy one line back to Claude; the chat way stays. Builds on `make.py`.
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
