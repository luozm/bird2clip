# Test material

What needs real files, real pictures or real people: what each has been proven on, and what it
still needs. What depends on the code alone is tested on made-up clips in `scripts/selftest.py`
and is not listed here. Where each file lives stays out of the repo, in `local/` (git-ignored).

## Camera files

How a camera stores its files. The picture does not matter: a second of anything will do.

| Camera | Read and proven | Not yet checked |
|---|---|---|
| Sony A7 V | ARW bursts (via DNG); 4K 60p video, whose data track an .mp4 cannot hold | location in its video and photos; log and HDR video |
| Nikon Z50 II | NEF bursts (via DNG) | video; location |
| Canon R8 | CR3 bursts at 40 fps (once read as 30) | developing its RAWs; video; location |
| Fujifilm, OM System | samples carry no sub-second time, so their bursts cannot be listed | everything else |
| None yet | — | JPEG and HEIF bursts, phone video, 1080p video |

## Real pictures

What is in the picture: the photographer's own clips.

| Feature | Proven on | Still needs |
|---|---|---|
| Lock (perched video) | Sony A7 V, 4K 60p, handheld | a phone video |
| Follow (flight) | Sony A7 V RAW bursts, 30 fps | real flight video |
| Bursts | Sony A7 V ARW, Nikon Z50 II NEF, Canon R8 CR3 | vertical frames |
| RIFE fill and 30 fps | Sony A7 V bursts, 12 and 5 fps | — |
| RAW development | Sony A7 V (via DNG) landing and plain sky; Nikon Z50 II (via DNG) | Canon R8; a pale bird; several birds |
| Dark bird (shadows.py) | Sony and Canon clips, black birds | video, pale birds, several birds |
| Shape | 3:4; 9:16 on Sony bursts | 9:16 on video |
| One command (make.py) | Sony A7 V: flight with missed frames, perched 5 fps, dark bird developed and JPEG, 2x slow; 4K owl video | phone video, Nikon and Canon bursts, a flying-bird video |

## People and machines

The steps are in [LAUNCH.md](LAUNCH.md); each run goes in [TRIALS.md](TRIALS.md).

| What | Done | Still needs |
|---|---|---|
| Install to first clip on a Mac without the tools | — | the clean-Mac test |
| A photographer who doesn't code | once, v0.2.0: a second account on a Mac whose Homebrew another account owns (TRIALS.md) | on their own Mac |
| Windows | — | everything |
