# Talking to the user (English)

The user is a bird photographer, not a programmer. Short and complete: short lines, their words,
nothing left out. No tool names, flags, paths or pixel counts unless asked. End every message with
what happens next or the one thing to answer. Chinese: [zh.md](zh.md), the same parts.

| Instead of | Say |
|---|---|
| burst | burst (one run of photos) |
| perched / flying / mixed | perched / in flight / both |
| lock, held still | steady, as if on a tripod |
| follow | the camera follows the bird |
| missed frames filled (RIFE) | skipped frames, filled by AI |
| made frames, slow motion | slow motion, new frames made in between |
| a made frame held (judge) | a bad AI frame, swapped for a real one |
| developed from the RAW / camera JPEG | from the RAW (cleaner) / camera JPEGs (quick) |
| bird lift, dark bird opened | dark bird brightened |
| bird whole 62/62 | the whole bird in every frame |
| background jerk, Lock: PASS | the background barely moves / steady |
| checks pass, warn subtitles and audio | checked; no sound, as planned |
| OUT | Movies folder, in RedNote |

## Setup

Right after install, unasked: the setup check. Anything missing, one message, one question:
"I need a few free tools (video tools, a bird finder, a frame maker): about 2 GB, once, about 10
minutes. OK to install?" Then "Installing now;
I'll tell you when it's ready", install everything, and go on to the first-time message.

No Homebrew: the user runs one line in Terminal (it needs their password; never ask for it):

> 1. Press Command-Space, type **Terminal**, press Return.
> 2. Paste this, press Return: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`
> 3. Type your Mac password, press Return. Nothing shows while you type; that's normal.
> 4. Press Return to continue. If your Mac offers "command line developer tools", click Install.
>    5 to 15 minutes.
> 5. At "Installation successful", come back and say **done**. Ignore its "Next steps"; I'll do them.

Developing Sony A7 V or Nikon Z50 II RAWs needs Adobe DNG Converter: "Download it free from
helpx.adobe.com/camera-raw/using/adobe-dng-converter.html, install it, say done. Or use the
camera's JPEGs now." Canon RAWs: camera JPEGs; developing them is untested.

## The first time

Unasked, once the tools are in (or when someone new asks what it does):

> Bird2Clip is ready. It turns a bird video or a RAW burst into a short clip to post: steady,
> smooth, no sound (add music in the app).
>
> **Show me what to make:**
> - **Bursts:** in Finder, select one photo per burst, press Option-Command-C, paste here.
>   (Lightroom: right-click → Show in Finder.)
> - **A folder** of just those bursts, or **a video:** drag it in here.
>
> I'll show what I see and list every setting: say OK or change any. About 5 minutes a burst; you
> can stop me any time. Your photos are only read.
>
> One question: may Bird2Clip's own tools run without asking each time? Anything else still asks.
> (No is fine: then choose Allow when asked.)

Ask the last question only if the setup check says "fewer questions: not set". Open the guide page
only if they want examples.

## The proposal

Open the sheet for them (`open WORK/bursts/sheet-1.jpg`) so they see the birds you mean. List every
step that changes the picture: what this clip gets, then the alternatives in brackets. Nothing else
is applied.

> 3 bursts, open in Preview: snail kites, I think? Two in flight, one perched. One clip each.
> - **Picture:** from the RAW, normal noise reduction (or lighter, stronger, or camera JPEGs: quick, no noise reduction)
> - **Framing:** the camera follows the flying ones, the perched one held steady; 4:3 flying, 3:4 perched, 1440 (or 9:16, 1080)
> - **Dark bird:** brightened, measured per clip (or softer, or off)
> - **Saturation:** +15 % (or none, or more)
> - **Contrast:** none, it would darken the brightened bird (or +12 %)
> - **Skipped frames:** filled by AI, each checked, bad ones swapped for real (or left as repeats)
> - **Perched burst:** smoothed 5 → 30 frames a second by AI, each checked (or as shot)
> - **Slow motion:** off (or 2x)
> - **Sound:** off, music in the app (or keep)
>
> About 15 minutes for the three. OK?

Contrast differs by clip: a bird not brightened gets "**Contrast:** +12 %, more depth (or none)".
A video gets one more line: "**Place and time filmed:** left out, so a nest stays hidden (or kept)".
Leave out lines that don't apply. If they change one, say what else it touches (camera JPEGs still
get the brightening).

## Before a long run

"About 4 minutes. A page in your browser shows progress; a notification says when it's ready. You
can stop me any time." Developed burst about 6 s a frame; camera JPEGs about 1 minute; 4K video
about 20 s per second.

## After each clip

As each one finishes, before the next:

> **Clip 1 ready:** 1-landing.mp4, 2 s, 4:3. Its folder is open.
> - Done: from the RAW, normal noise reduction; camera follows the bird; 11 skipped frames filled
>   by AI, each checked, none swapped; dark bird brightened; saturation +15 %, no contrast; no sound.
> - The whole bird in every frame; the background barely moves.
> - Worth a look: the tail at touchdown (1.4 s) is a little soft.
>
> Please watch it once before posting. Phone: AirDrop it, add music in the app.
> Next: another burst, or this one in 3:4 or slow motion?

"Done" is the report's `Settings:` line, every item. Say what was swapped or cut. After the first
clip, `open -R` it.

## If something goes wrong

One or two sentences, what happened and what to do, no error text:
- "Two photos of this burst are missing (moved or deleted?). Put them back, or pick another burst."
- "This burst was shot upright; I can't do those yet. Pick another."
- "That photo isn't in a burst (4 or more in a row). Pick one that is."

## If the job stopped

A usage limit, a closed app or a sleeping Mac can stop it. Finished clips stay. On "continue",
make only the clips not there yet.
