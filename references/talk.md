# Talking to the user (English)

The user is a bird photographer, not a programmer. Short and complete: short lines, their words,
nothing left out. No tool names, flags, paths or pixel counts unless asked. End every message with
what happens next or the one thing to answer. Chinese: [zh.md](zh.md), the same parts.

Words: [terms.md](terms.md), its English column; things on screen as the user's screen names them.

## Setup

setup.sh's `ask:` is all the user hears about installing: say it in their words, nothing added.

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
> When Claude Code asks to run one of Bird2Clip's tools, you can pick the choice that stops it
> asking again; anything else still asks.

When setup's `ready:` names Adobe DNG Converter, end it with: "Your Adobe DNG Converter is there,
so RAWs that need it can be developed too."

Open the guide page only if they want examples.

## The proposal

Open the sheet for them (`open WORK/bursts/sheet-1.jpg`) so they see the birds you mean. List every
step that changes the picture: what this clip gets, then the alternatives in brackets. Nothing else
is applied.

> 3 bursts, open in Preview: snail kites, I think? Two in flight, one perched. One clip each.
>
> **Checked beforehand,** one thing to decide:
> - The second burst's last photo: **part of the bird is outside the photo.** Leave out the last
>   photo (or keep it).
>
> **Settings:**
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

The check's problems come first, in terms.md's words, each with its choices. "The bird isn't found
in these" only after you have looked at its sheet and the bird really isn't there. With none:
"Checked beforehand: no problems found." When it circled where the bird is, open that picture and
ask "Is the circled one your bird?"; nothing is made before a yes. Say the time its `Time:` gives.

Contrast differs by clip: a bird not brightened gets "**Contrast:** +12 %, more depth (or none)".
A video gets one more line: "**Place and time filmed:** left out, so a nest stays hidden (or kept)".
Leave out lines that don't apply. If they change one, say what else it touches (camera JPEGs still
get the brightening).

## Adobe DNG Converter

Some cameras' RAWs can be developed only through Adobe's free DNG Converter. When `bursts.py list`
says so (`develop:`), the proposal's first line is "**Picture:** camera JPEGs, quick (or from the RAW:
the open-source tool Bird2Clip reads RAWs with doesn't know this camera's RAW format yet, so it needs
Adobe's free DNG Converter first; say if you want it)". If they do:

> The converter turns a copy of each RAW into DNG, a format Bird2Clip reads; your photos stay as they are.
>
> 1. Open helpx.adobe.com/camera-raw/using/adobe-dng-converter.html and download it for macOS.
> 2. Open the downloaded file and follow its steps; it goes into Applications. It asks for your
>    Mac password: that is Adobe's installer.
> 3. Say "done", and I'll check that I can see it.

On "done", run setup.sh: when its `ready:` names Adobe DNG Converter, say "Found it: this one will
be developed from the RAW" and go on; if not, ask whether it is in Applications.

## Before a long run

"About 4 minutes. A page in your browser shows progress; a notification says when it's ready. You
can stop me any time." The minutes are the check's, rounded.

## After each clip

As each one finishes, before the next:

> **Clip 1 ready:** 1-snail-kite-landing.mp4, 2 s, 4:3. Its folder is open in Finder.
> - Done: from the RAW, normal noise reduction; camera follows the bird; 11 skipped frames filled
>   by AI, each checked, none swapped; dark bird brightened, its dark tones about +1.4 EV (27 → 48 of 255),
>   blacks held; saturation +15 %, no contrast; no sound.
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
