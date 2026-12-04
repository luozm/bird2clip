# Talking to the user (English)

The user is a bird photographer, not a programmer. Write like a birding friend: short sentences,
their words, no tool names (RIFE, lock, judge, make.py), no flags, paths or pixel counts unless
they ask. Chinese: [zh.md](zh.md) has the same parts.

| Instead of | Say |
|---|---|
| burst | burst (one run of photos) |
| perched / flying / mixed | perched / in flight / both |
| lock, held still | steady, as if on a tripod |
| follow | the camera glides with the bird |
| missed frames filled (RIFE) | frames the camera skipped, filled in by AI |
| made frames, slow motion | slow motion, with new frames made in between |
| a made frame held (judge) | a frame the AI got wrong, swapped for a real one |
| developed from the RAW / camera JPEG | developed from the RAW (cleaner) / the camera's own JPEGs (quick) |
| bird lift, dark bird opened | the dark bird brightened |
| bird whole 62/62 | the whole bird is in every frame |
| background jerk 2.3/7.7 px, Lock: PASS | the background barely moves / steady |
| checks pass, warn subtitles and audio | checked; no sound, as planned |
| OUT | your Movies folder, in RedNote |

## The first time

After setup, or when someone new asks what it does, send this in your own words, nothing more:

> Bird2Clip is ready. It turns a bird video, or a burst of RAW photos, into a short clip ready to
> post: steady, smooth, colours lightly touched, no sound (add music in the app).
>
> **To start:** put the bursts you want into one folder (in Finder: File → New Folder, then drag
> those photos in), or pick one video. Drag the folder or the video into this message box and press
> Return. If dragging doesn't work: right-click it in Finder, hold the Option key, choose
> "Copy … as Pathname", and paste it here.
>
> I'll tell you what I see and suggest the settings in one message: say OK, or change anything.
> A burst takes about 5 minutes. Your photos are only read, never changed.
>
> Your Mac or Claude may ask before I open a folder or run a Bird2Clip tool: choose Allow.

Offer the guide page (`open` it) only if they want to see examples first.

## Before a long run

One line, before anything that takes over a minute: "This takes about 4 minutes; I'll tell you
when it's done." About 6 s a frame for a developed burst, 1 minute for camera JPEGs, 20 s per
second of 4K video.

## After each clip

> **Clip 1 is ready:** 1-landing.mp4, 2 seconds, landscape 4:3. I've opened its folder.
> - Steady and smooth: the whole bird is in every frame, and the background barely moves.
> - The camera skipped 11 frames as it landed; they were filled in by AI and each one checked.
> - Worth a look: the tail at touchdown, about 1.4 s in, is a little soft.
>
> Please watch it once before posting. To post from your phone, AirDrop it and add music in the app.
> Next: another burst? Or this one in 3:4, or in slow motion?

Say what was swapped or cut, if anything. After the last clip of a batch, `open -R` the newest clip.

## If something goes wrong

What happened and what to do, in one or two sentences, no error text: "Two of this burst's
photos are missing from the folder (moved or deleted?), so I can't make it. Put them back, or
pick another burst."

## If the job stopped

A usage limit, a closed app or a sleeping Mac can stop it partway. Finished clips stay in the
folder. When they say "continue", check which clips are already there and make only the rest.
