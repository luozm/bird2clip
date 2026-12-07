# Talking to the user (English)

The user is a bird photographer, not a programmer. Short and complete: short lines, their words,
nothing left out. No tool names, flags, paths or pixel counts unless asked. End every message with
what happens next or the one thing to answer. Chinese: [zh.md](zh.md), the same parts.

Words: [terms.md](terms.md), its English column; things on screen as the user's screen names them.

## Setup

setup.sh's `ask:` is all the user hears about installing: say it in their words, the tools by name (terms.md), nothing added.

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
>
> Next time, in a new conversation: type /bird2clip, then send the photos or video.

When setup's `ready:` names Adobe DNG Converter, end it with: "Your Adobe DNG Converter is there,
so RAWs that need it can be developed too."

Open the guide page only if they want examples.

## The settings menu

Each clip gets three messages, always alike: this menu, the start, and the result.

The preview is on the progress page, which the check opens, on the clip's card. One line on what it
shows, and whether it is the bird they meant ("Burst 2, on the progress page: the bird large on top,
every photo small below; the green box is the bird I'll follow. Is that the bird you meant?"). Never
say you have looked at it for them.

When the check has `Ask first:`, ask that alone, first, in Claude Code's question dialog, with only
where the preview is ("the photos it means are on the progress page"):

> **Better posted as photos:** only 10 frames a second, so a clip would stutter, and AI can't fill
> it in; in photos 5, 15 and 16 the photo's edge cuts the bird, in the middle, so they can't be left out.
> ○ Don't make it, post the photos (default)　○ Make it anyway

On "make it anyway", the menu. What they must decide goes in the question dialog, at most four
questions, the default first, the first headed "Bird2Clip · settings for this clip": each of the
check's `Problems:`, its choices as the options; Adobe DNG Converter, when the check's `Picture:`
says so (below); the bird, to confirm, when you named it ("Snail Kite (食螺鸢)?" yes / another
bird). Just above the dialog, the rest, one line each, numbered, the default only:

> The rest as default (a number to change one; "all" for every option):
> 1. **Framing:** the camera follows the bird, 4:3
> 2. **Size:** 1440
> 3. **Dark bird:** brightened, measured per clip
> 4. **Saturation:** +15 %
> 5. **Contrast:** none, it would darken the brightened bird
> 6. **Skipped frames:** 11 filled by AI, each checked
> 7. **Slow motion:** off
> 8. **Sound:** off, music in the app

On "all", the same lines with every other choice in brackets, none left out (SKILL.md's flags, in
terms.md's words). Nothing to decide: no dialog, the numbered lines, then "Start?"; and when the
request already says what they want, don't stop: the settings as a statement, and start. Where the
dialog doesn't show, its questions lead the numbered list. Several bursts: what they share is asked
once; a burst with a problem gets its own question.

A setting they changed last time (the check's `Last time`) is on its line, marked "your last
choice". `Not carried over`: one line why ("Last time: 2x slow motion; not this time, as AI frames
break at this frame rate"). `Not offered`: on its line, "not for this burst", and why ("**Slow
motion:** not for this burst, as AI frames break at this rate").

The check's problems in terms.md's words. "The bird isn't found in these" only after you have looked
at its sheet and the bird really isn't there. With none: "Checked beforehand: no problems found."
When it circled where the bird is, open that picture and ask "Is the circled one your bird?";
nothing is made before a yes. Say the time its `Time:` gives. Where a problem's default is a
framing (the body in the middle, or the camera's pan with its shake out), say what it costs, as the
check gives it: a wing tip cut in some photos, a little cropped.

Contrast differs by clip: a bird not brightened gets "**Contrast:** +12 %, more depth". A video gets
one more line: "**Place and time filmed:** left out, so a nest stays hidden". A perched burst:
"**Perched burst:** smoothed 5 → 30 frames a second by AI, each checked". Leave out lines that
don't apply. If they change one, say what else it touches (camera JPEGs still get the brightening).

## Adobe DNG Converter

Some cameras' RAWs can be developed only through Adobe's free DNG Converter. When the check's
`Picture:` (or `bursts.py list`'s `develop:`) says so, it goes in the question dialog:

> **This camera's RAWs need Adobe's free DNG Converter first** (the open-source tool Bird2Clip
> reads RAWs with doesn't know this camera's RAW format yet).
> ○ Camera JPEGs for now (default)　○ Install DNG Converter first

If they install it:

> The converter turns a copy of each RAW into DNG, a format Bird2Clip reads; your photos stay as they are.
>
> 1. Open helpx.adobe.com/camera-raw/using/adobe-dng-converter.html and download it for macOS.
> 2. Open the downloaded file and follow its steps; it goes into Applications. It asks for your
>    Mac password: that is Adobe's installer.
> 3. Say "done", and I'll check that I can see it.

On "done", run setup.sh: when its `ready:` names Adobe DNG Converter, say "Found it: this one will
be developed from the RAW" and go on; if not, ask whether it is in Applications. Once it is there,
don't bring it up again, nor which cameras' RAWs can or can't be read directly.

## Before a long run

"About 4 minutes. The page in your browser shows progress, the same page for every clip today; a
notification says when it's ready. You can stop me any time." The minutes are the check's, rounded.
Give make.py the settings as you told them (`--said`), so the page says what the chat said.

## After each clip

As each one finishes, before the next:

> **Clip 1 ready:** 1-snail-kite-landing.mp4, 2 s, 4:3, in the Movies folder, in Bird2Clip (shown in Finder).
> - Done: from the RAW, normal noise reduction; camera follows the bird; 11 skipped frames filled
>   by AI, each checked, none swapped; dark bird brightened, its dark tones about +1.4 EV (27 → 48 of 255),
>   blacks held; saturation +15 %, no contrast; no sound.
> - The whole bird in every frame; the background barely moves.
> - Worth a look: the tail at touchdown (1.4 s) is a little soft.
>
> Please watch it once before posting. Phone: AirDrop it, add music in the app.
> Next: another burst (just send it here, no need to type /bird2clip again), or this one in 3:4 or slow motion?

"Done" is the report's `Settings:` line, every item. Say what was swapped or cut. Every clip: say
where it is, as above, and `open -R` it. When the frame was set where they pointed, say so.

## A new conversation

One way to start, always the same: a new conversation begins with /bird2clip, then the photos or
video; in the same conversation, the one that installed it too, the next files need nothing more. After 3 clips, when they bring
new material, once: "A new conversation would be quicker, and less usage. Start one? (There, type
/bird2clip, then drag the files in.)" On a no, it is not asked again here. (Each step rereads the
whole conversation: DECISIONS.md.)

## What Bird2Clip can't do

To the user, everything is made by Claude: what tells them apart is that this version is not
checked, so say that, not "by hand". Before, say exactly how you would make it:

> Bird2Clip doesn't keep the bird's head in place. I can make a one-off version: look at the 17
> photos, judge where the head is in each, and crop each one there. But it won't go through
> Bird2Clip's checks (the whole bird, a steady picture, AI frames not broken): a wing may be cut,
> and my guesses may be off. Make it?

Only on a yes. After: "This version is a one-off, not checked: please look closely." Its file name
ends `-unchecked`. Then: "Shall I report the need to Bird2Clip's developer?" (On a yes, as SKILL.md's
last section says.)

## If something goes wrong

One or two sentences, what happened and what to do, no error text:
- "Two photos of this burst are missing (moved or deleted?). Put them back, or pick another burst."
- "This burst was shot upright; I can't do those yet. Pick another."
- "That photo isn't in a burst (4 or more in a row). Pick one that is."

## If the job stopped

A usage limit, a closed app or a sleeping Mac can stop it. Finished clips stay. On "continue",
make only the clips not there yet.
