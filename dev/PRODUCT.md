# What this is

A skill that turns a bird photographer's video or photo bursts into short clips ready to post,
with no video editor and no programming. The photographer talks to Claude; Claude runs the tools.

## The one idea

**Remove the photographer's hand, keep the bird's motion.** Shake goes, the bird's own movement
stays. Every frame the camera took is kept exactly; frames are made only where the camera missed one.

## Boundaries

Changing one is a deliberate decision, recorded in [DECISIONS.md](DECISIONS.md).

- **Source files are read-only.** Write only to the work folder and the output folder.
- **Real frames are kept exactly.** Made frames fill only short gaps (about 0.1 s at most).
- **No music or other copyrighted material in the file.** Music is added in the posting app.
- **No location or time in the clip unless asked.** Nothing of the source's metadata goes with it by default: a nest or a rare bird stays unfindable.
- **Measured, then watched.** Every result is checked by measurement; the photographer watches once before posting.
- **Local only.** Nothing is uploaded.
- **Standalone.** Needs only the open-source tools it installs, and no other app; one exception:
  developing RAWs that LibRaw does not know needs the free Adobe DNG Converter (DECISIONS.md).
- **The photographer chooses.** The skill offers what it can do first, and asks before any choice that changes the result.
