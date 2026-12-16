# Decisions

One entry per choice, with its reason. Measurements are in [references/lessons.md](../references/lessons.md).
Add an entry when you make a choice the next person might undo without knowing why.

- **Our own lock instead of ffmpeg's tripod stabilizer.** The stabilizer lost lock once the camera
  drifted about 1/7 of the frame, and took about an hour on 4K. `lock.py` took under a minute and did not slip.
- **Follow a flying bird along its path through the scene, not its place in the frame.** Following
  the frame put the hand's shake back into the background.
- **Plain sky switches follow to frame mode.** The camera can't be measured against plain sky; a
  second match on land only decides which mode to trust.
- **RIFE for made frames, not ffmpeg's minterpolate.** minterpolate made fast wings see-through and doubled.
- **Real frames pass through RIFE untouched.** Checked pixel for pixel.
- **No joined montages.** Seconds pass between bursts, so a cut jumps. The photographer arranges
  clips in the posting app.
- **Bursts: frames at most 250 ms apart, split where a pause is over 3.5x the usual interval.**
  A longer pause is another moment.
- **Muted by default.** A copyrighted track in the file gets the post muted or held back.
- **Every clip ends with `finish.py`, which copies the picture with none of the source's metadata.**
  A made-up video's location tag reached the finished clip; a posted clip with one shows where a
  nest is. All metadata goes, not only locations, as each camera stores its own way; the colour
  labels are part of the picture and stay. As with every setting, the photographer can keep it
  (`--keep-metadata`), and the proposal and the `Settings:` line say which.
- **Every write goes to a named output.** One tool once wrote a 228 MB file beside the source.
- **Standalone.** No dependence on any other app: bursts and bird detection come from the files.
- **Burst rate is the mean of the ordinary gaps, and two real frames never share a place.** The
  median read a 40 fps camera that records time to 10 ms as 30 fps and dropped a quarter of the frames.
- **Species and flying or perched come from the agent looking at a sheet of bird crops.** Measured
  motion could not tell flying from perched (the two groups overlap), so no threshold guesses it.
- **Bird2Clip does not identify birds, and shows only eBird's names for them.** The agent names the
  bird from its look, in English and Latin; `names.py` gives eBird's name from `names.tsv`, and the
  user confirms it before it names a file. No identification model: Bird2Clip makes clips, and a
  name only has to be right and easy to check (the owner, 2026-12). The agent's own Chinese for a
  Snail Kite was a word-for-word translation (蜗鸢; eBird and 懂鸟: 食螺鸢), and names move: Barn Owl
  is three species now, and Circus cyaneus no longer means the American harrier. So both names are
  looked up, and a split or a disagreement lists the candidates instead of picking one.
- **eBird's list, shipped with the skill, not fetched.** Photographers check names in eBird and
  Merlin, which show these; it is redone each year with eBird's taxonomy (懂鸟 still shows IOC 14.1),
  and in its 2026 list every species has a Simplified Chinese name. Shipped, it works offline, is the same
  on every Mac, and the self-test reads it. It comes from eBird's published download, cited as eBird asks.
- **Clips go to Movies/Bird2Clip, one folder per outing (date and place); the bird is in each clip's
  name, in English, plain** (`1-snail-kite-landing.mp4`). A folder named for one bird could not hold
  a day with two. A file name is for finding and sorting, not reading: eBird's English name is one
  name per bird, the same for every user, and safe wherever the file goes (Chinese paths were never
  tried through the chain); the user hears the bird in their own language in the chat. A remake goes
  beside the first as -v2; nothing is replaced unasked (the owner, 2026-12).
- **Names in the language the user writes in:** Chinese first when they write Chinese, English
  otherwise; any of the three forms on the user's choice, kept on the Mac. The Mac's languages and
  input methods are not read (the owner, 2026-12-12: as the conversation goes; reading the Mac looks
  too wide): the first outside tester wrote only English and wanted the Chinese name too, which is now
  a choice they make once.
- **The detector is Ultralytics YOLO11 (yolo11l-seg, AGPL-3.0), pinned, installed by uv on first use,
  run offline with usage reporting off.** It is the same model the skill used before, so clips look the same.
- **The skill is AGPL-3.0,** because the detector is, and Ultralytics asks the same of anything that uses
  it. Nothing changes for someone running it on their own computer. Most skills on GitHub are MIT;
  they have no copyleft parts. The guide's photos and videos are the photographer's, outside the licence.
- **RAWs are developed on request: RawNIND denoise on the sensor data, then matched to the camera's
  own JPEG.** The photographer's Lightroom edit showed the camera JPEG with our lift was far behind.
  One tone curve and one colour fit per burst, from six frames, so the burst cannot flicker.
- **A remake takes the photos developed for the last version, when its noise reduction and dark-bird
  brightening are the same,** and develops the whole run again otherwise, so a clip's photos keep one
  tone curve. Developing was most of every remake: the owner's fresh-account test (2026-12-11) waited
  minutes for a second version that changed only the framing.
- **Developing runs on the Mac's GPU, as the denoiser already did,** with the same formulas: the CPU
  half of each photo (tone, colour, detail) was the larger half, and nothing had decided it; it had
  simply never been timed by step. Not done: developing only the part of the photo the clip uses,
  which would halve it again but makes every change of framing or shape develop anew; nor
  starting to develop before Make is pressed (the owner, 2026-12-12: the Mac would work unasked,
  for photos the user may not want made).
- **Adobe DNG Converter for RAWs LibRaw does not know** (Sony A7 V compressed, Nikon Z50 II). It is free,
  runs locally, and is the only tool that read them; an exception to "open-source only", the photographer's call.
- **A dark bird is opened with its blacks held and its local contrast raised,** fitted to the
  photographer's own Lightroom edit of one frame. Lifting the blacks most, the first try, made it flat and grey.
- **The lift is a soft ellipse around the bird, as a radial filter is drawn, not the bird's outline.**
  Lifting inside the outline left an edge around the bird against trees that the photographer saw at
  once; the ellipse lifts the dark tones just around the bird too, so there is none. It follows the bird
  smoothly (box steadied over five frames), so it cannot blink where the detector misses a wing.
- **Every step that changes the picture is a setting the user sees and can turn off.** The proposal
  lists each with its default (noise reduction, dark-bird brightening, colour, AI-filled frames,
  smoothing, checking of made frames, slow motion, sound, shape), and the report's `Settings:` line
  names each as applied. A default nobody was told about takes the photographer's control away,
  even when it looks better.
- **The material is checked before anything is made, and what may go wrong is shown with the
  settings.** v0.2.0's outside tester learned of a choppy 10 fps flight and a bird the window could not
  hold only from the reports, after waiting for the clips. Bird2Clip is an editing tool, not a chat
  (the owner, 2026-12): a quick pass on small frames finds such problems first, and the photographer
  chooses to change the plan or go ahead. Saying it afterwards is honest, but it is not control.
- **What the user must decide comes in Claude Code's question dialog; the rest is numbered, one
  line each, its default only, and "all" lists every option.** The same tester read "Here's what I
  suggest" with choices in brackets as advice, and later did not remember being shown any settings.
  On v0.4.0's fresh account Claude never opened the dialog: its own description keeps it for
  decisions with no sensible default, which a whole settings menu is not. The owner found the list
  with every alternative in brackets too much at once, and still short of options when read
  closely; numbers let them point at one (2026-12-07). A setting the user changed is offered again
  next time, unless the check rules it out, which is said.
- **A bird that crosses more of the photo than the window can travel: by default a smaller window
  that keeps the body steady,** with how many frames lose a wing tip said first; the whole bird,
  moving, is the other choice. On the 10 fps osprey the head crossed about 65 % of the photo's width
  while the window could move 29 %, so the window sat at the photo's edge in 9 of 17 frames and the
  bird drifted 363 px from the centre. A body held still reads as a steady shot; a lost wing tip is
  a known, named cost.
- **A bird cut by the photo's edge, or missing, at a burst's start or end: those photos are dropped
  by default; in the middle, never.** At the ends it only makes the clip shorter; inside, a dropped
  photo is a jump, so the clip goes on and the report says where. Cut by the edge in the middle, it
  decides whether to make the clip at all, asked first with a low frame rate (below): it cannot be
  left out, and the owner judges it may spoil the clip on its own (2026-12-07). "Bird whole" counted a bird cut by
  the photo's edge as whole, which hid the osprey's problem: it no longer does.
- **A flock, or a camera panning with the birds: by default the camera's own pan, smoothed** (the
  shake out, the pan kept, a little cropped); as shot, or following one bird, are the choices. On a
  4K flock the lock slipped, and follow's window hopped from bird to bird. Where the camera's
  movement cannot be measured (the two measures disagree, as on surf with a flock), it comes out as
  shot and the report says so: the measure there threw the window across the photo.
- **The frame follows the middle of the bird's outline; the box sizes it.** Spread wings swing the
  box's middle; the outline's strays less (lessons.md).
- **Flight under 15 fps is asked about first and alone, "better posted as photos", not made by
  default; made anyway, it is as shot, with no AI frames: no filling, no slow motion.** Smoothed to
  30 fps, the 10 fps osprey's made frames scored a median 0.085 on the judge, where 0.024 is usual,
  and six went over its 0.12 line; as shot, it is choppy. 15 sits between that and 30 fps, which
  works; a 20 fps flight should place it (TEST-MATERIAL.md). The owner: the frame rate decides
  whether to make it at all, the rest is detail, so it comes first, on its own (2026-12-07). On
  v0.4.0's test, slow motion chosen for an earlier clip was carried onto the 10 fps osprey: 11 of 16
  made frames were held and three more were broken by eye. It is neither offered nor carried over
  there, and make.py refuses it.
- **A dark bird is opened on every clip by default, by the same measure,** not only on developed bursts: camera
  JPEGs and videos go through shadows.py, which chooses the amount as develop.py does (the bird's dark
  tones to 45 of 255) and leaves a bird that is not dark alone; an opened bird is graded with
  saturation alone. Before, switching to camera JPEGs dropped the lift without a word, and shadows.py
  still used the old fixed amount: a delivered JPEG clip had the bird crushed to black.
- **The lift's strength is set per burst, from how dark the bird is,** and a developed burst gets no
  contrast in the grade. A fixed lift left a backlit wing black, and the grade's contrast crushed what
  it opened. One amount per burst, so it cannot flicker.
- **Saturation and contrast in four steps: Off, Low, Standard, High,** as camera menus give them, no
  percentages and no slider (the owner, 2026-12-12): a percentage means nothing to a photographer, and
  each step is tried on real clips before it is offered. Standard is the amount the owner approved on
  the overcast owl (+15 % and +12 %); contrast is still never added to a brightened bird, at any step.
- **The camera JPEG's finest detail goes back after the denoise** (0.6 of it, everywhere). The denoiser
  left 30 % of a pale wing's fine detail; the photographer found the bird less clear than the burst.
  The JPEG is first moved onto the RAW, by a shift measured on tiles across the picture and fitted as
  a lens correction is (a move and a stretch from the centre), once per burst: on a Nikon Z50 II the
  JPEG lay 2 to 4 px off, its detail drew a light second edge beside the bird's, and the bird stayed
  soft. Placed by whole pixels only, as before, it was right on a Sony and wrong on the Nikon.
- **Sony, Canon and Nikon RAWs only, for now.** They are what it has been proven on.
- **Setup is one script, `setup.sh`, with a pinned list (`scripts/tools.txt`), and asks no password.**
  The outside tester's install stalled on a Homebrew another account owned, and Homebrew's installer,
  a folder's owner and Apple's developer tools all ask for a password. So nothing comes from Homebrew:
  uv, ffmpeg, ffprobe and ExifTool are downloaded into Bird2Clip's own folder, each checked against
  the SHA-256 its maker publishes, beside RIFE and the bird detector as before. On its own setup.sh
  only checks and prints a plan in fixed lines (ready, install, ask, next), so the agent reads one
  script's output, not instructions to interpret. The one password left is Adobe's installer's, for
  RAWs only its converter reads, which their camera JPEGs do without.
- **Setup's question is the whole message, answered in the chat.** In v0.3.0 the agent read
  setup.sh before running it and passed on what it read (each tool, "no password", the checksums),
  and the question's "Choose Allow on the next prompt" pointed at nothing: in the app's own mode no
  prompt came, and had the agent taken the Allow for a yes, 1.8 GB would have come unasked. So the
  ask says size and folder and asks; `next:` runs on the yes.
- **The words users read come from one table, references/terms.md, and a check holds texts to it.**
  The owner, on an English Mac, could not follow 访达 or 影片 (Apple's Chinese names for Finder and
  Movies) and found words coined or carried over from English odd (抽图, 降噪标准, 短边 1440).
  Checking each sentence does not scale to Windows or another app. So each thing users read is a row
  (English, Chinese, where it is on screen, words found wrong), the owner OKs rows once, and
  checkdocs refuses a word found wrong in any text a user reads. On-screen names are English first
  with the Chinese in brackets, Finder（访达）, as a Mac or PC may show either language.
- **Scripts run on Bird2Clip's own Python, pinned in tools.txt.** A PATH trace after v0.3.0 showed
  uv running macOS's `python3` to see what it is, and `install_name_tool` when it installs a Python
  of its own: on a Mac without Apple's developer tools each is a stub that pops up their installer,
  and a second account on a Mac that has them cannot show it. A standalone Python (python-build-
  standalone, checked against its published SHA-256) given to uv, with its own downloads and any
  building from source off, runs none of them; the self-test runs scripts with stand-ins for those
  stubs first on the PATH, and fails if one is called.
- **Everything Bird2Clip installs stays in one folder, so it can be removed whole.** uv's downloads
  (the bird finder's 1.4 GB of packages) went to uv's shared cache, mixed with other programs'; they
  now go to Bird2Clip's folder (run.sh). `setup.sh --uninstall` says what goes and what stays, asks,
  and removes that folder and the installed skill, never a developer's checkout. The user's clips
  stay, and so does Adobe DNG Converter, which they installed from Adobe.
- **Adobe DNG Converter comes up when a burst needs it, not at setup.** Said at setup it named
  cameras the user may not have, gave no steps, and was said even with the converter there. Which
  RAWs need it is LibRaw's answer, so `bursts.py list` asks LibRaw (one RAW per camera) and the
  proposal offers camera JPEGs or installing it; setup's `ready:` names it once it is there.
- **ffmpeg is Martin Riedl's static build for Apple Silicon** (9.1, signed, only macOS's own
  libraries, libx264 and text drawing), as FFmpeg publishes none for the Mac; on a real clip it made
  the same pixels as Homebrew's 9.1. ExifTool is its own archive, run by macOS's perl; it listed real
  bursts as Homebrew's did. uv brings its own Python, so every script runs through `run.sh` with uv
  and the system's python3, with its developer-tools prompt, never comes up.
- **A burst with files gone from the folder is not exported.** A hole in the file numbers is a frame
  the camera took; RIFE only makes frames the camera missed.
- **ffmpeg-skill is copied in (MIT, with credit),** not required as a separate install. Only the six
  tools used and their shared code, unchanged, so a newer release can replace them.
  Its wrong colour label after a grade is fixed with its own `--retag bt709`, not by changing its code.
- **A burst shot upright is stood up after its pictures are made.** A camera stores it on its side and
  writes the turn in each file's EXIF orientation; the RAW's sensor data and its embedded JPEG are both
  stored that way, so developing lines them up as they are (the JPEG read as stored), and only the
  pictures made are turned, with the camera's own JPEG tables. The bird is found on each photo stood
  up, and its box put back on the photo as stored: on its side the finder took a branch at the
  picture's edge for it, and the lift opened that instead of the bird. The shape still follows the bird (3:4
  perched, 4:3 in flight): a bird flying across an upright photo still needs room to fly. A burst the
  camera turned partway through stops, so the photos on one side of the turn can be picked; a mirrored
  one stops too (no camera was found writing it).
- **Shape per clip: 4:3 for wide action, 3:4 for an upright perched bird; 9:16 if asked.** On the landing,
  4:3 halved the worst background jerk (13.3 to 7.5 px): the wider window need not chase the wings.
- **A burst is made from the camera's JPEGs where the check measures them clean and the bird needs at
  most the least lift; else developed from the RAW.** Slowed with RIFE either way, not in the posting
  app. In a clip, a clean camera JPEG is sharper than the RAW developed, whose fine detail goes back
  only in part (a waxwing at ISO 220, the photographer: "dark and blurry"); a noisy one is grainy,
  and its grain made a clip 2.6x bigger; a dark bird lifted far shows the JPEG's blocks, which the RAW
  has not. Clean means no grain a clip would carry, not none seen in a still: a line drawn from stills
  sent ISO 2000 to the JPEGs; in a clip the grain moves every frame, and from about ISO 500 it showed
  and grew the file (lessons.md). So the check measures the JPEGs' noise and the lift the bird needs, and the page says
  which source and why; the user can take the other. The source is the photos', like the framing the
  bird's: it is not carried over from earlier photos. Blown feathers do not decide it yet: developing
  matches the camera's tones, so the RAW keeps no more of them than the JPEG.
- **Broken made frames are held, or cut where the camera slowed.** A held real frame is a 1/30 s
  pause; a run of them where the camera slowed is a stutter, so that end of the clip goes. The
  judge's measure holds the plainly broken; the photographer is told what was held and cut.
- **Whether AI frames can be made is Claude's to see, not a fixed number's.** No threshold tells a
  head turned between two photos from a small move, nor a ghost from motion blur: the judge's score
  of broken frames overlaps that of good ones (lessons.md). So before making, Claude looks at the
  bird in every photo; what AI frames can't make is a problem on the page with why, made without them
  by default, as the check's are; the user may still try. After making, the sheet shows the made
  frames the judge scored highest, where a broken one it kept hides; one Claude sees broken is held
  in the next version, the same settings, and said. The judge's own threshold stays, for when no
  one looks. Claude never looks at every frame: each picture it reads stays in the conversation.
- **One file per clip.** No version per platform and no separate master: the
  same file goes to any app, and the source is kept to remake it from.
- **The install message is short: Bird2Clip and a link to install.txt,** a plain page published
  with each release that holds the one command. The full command in the guide's box was code a
  photographer could not judge, and could make them wary; a GitHub page read through a fetch had
  come back summarized and flagged, where a few plain lines are read whole.
- **The install line is in the page's language** (帮我安装 Bird2Clip：… on the Chinese pages), so
  Claude's very first reply, and all after it, come in that language.
- **Chinese or English: whichever the user writes in, not asked.** A question that the first message
  already answers is one too many. The page keeps the language of the first message and has a switch
  (English / 中文) for that page only; the Mac's own language is not read (the owner, 2026-12-12: users
  would think it looks too widely). The fresh-account test's first message was files alone, so the page
  came in English: the guide's first step now asks for a short request with /bird2clip, and says both
  languages work.
- **One command per clip (`make.py`), the steps by hand in `references/chain.md`.** Each model call
  re-reads the whole conversation, and every image looked at stays in it, so a Pro user could hit the
  usage limit mid-job. `make.py` prints only the report, logs the rest, and makes one sheet to look at;
  the same frames and checks as the steps by hand (TRIALS.md). The light way is a folder holding only
  the bursts wanted; reviewing a whole card stays as the heavier option.
- **The sheet shows the bird, not only whole frames.** Claude shrinks every image to about 1568 px,
  so a small bird in a 4K frame arrives at about 150 px; a crop at the made frames where it moves
  fastest is where a broken frame would show.
- **A perched video's window is centred on the bird the detector finds,** and on a marked frame
  read by eye (`--bird X,Y`) when it finds none (a camouflaged owl among moss). 1440 falls back to
  1080 when the camera moved past a 1440 window's room in a 4K frame and the lock slipped.

- **No model named in the install steps.** A photographer doesn't know what a model is, and the
  app's default makes clips. The models differ in what they judge (only Opus caught a smeared made
  frame on the sheet, TRIALS.md), and since v0.6.0 Claude judges the made frames, so the difference is
  told where a reader looks for it: a question on the guide, with the Bird2Clip and model versions it
  was measured on. A skill's `model:` applies only to the turn a user types `/bird2clip`, and a switch
  mid-job re-reads the conversation uncached, so the skill sets none.

- **The chat is the interface, so the skill guides in it** ([references/talk.md](../references/talk.md),
  [zh.md](../references/zh.md)): a first message saying how to hand over a folder or a video, how long
  before a long run (the code's estimate), a plain report after each clip (no tool names or pixel counts), what to do next,
  and how to carry on after a stop. Until there is a page to click, this is all a new user sees.
- **Claude writes plain written language, with the page's names.** Short, complete sentences; no filler
  ("to be honest", 说实话) and no service phrases (您好, 为您处理); 你, not 您; each setting and button by
  its name on the page, so a choice offered in the chat is found there (the owner, 2026-12-12, choosing
  between Claude's own replies from the fresh-account test and the same replies rewritten). The
  colloquial style had Claude describe a setting in its own words ("the bird bigger, always in the
  middle") where the page said "Bird centred".
- **The first-time message is setup.sh's to print, word for word** ([first-time.md](../references/first-time.md)):
  the fresh-account test's install conversation had not loaded the skill, and summed up on its own
  without how to give it photos. Three numbered steps and what to do now, nothing else: the owner
  found the eight-point message slow to read (2026-12-12); what it dropped is on the page, in the
  guide, or said when it comes up (Lightroom, a new conversation after 3 clips).
- **Bird2Clip never edits the user's permission settings.** The skill's `allowed-tools` covers its
  tools only in the turn it is called; the "OK" after the proposal is a new turn, where each tool
  asks again. Setup once offered to add rules to `~/.claude/settings.json`: that text is what the
  outside tester's install had flagged as instruction-shaped, changing permissions is what safety
  checks distrust, and she declined it. Claude Code's own prompt can stop asking; the first-time
  message no longer says so, as the fresh-account test of v0.5.0 met no prompt at all (the owner, 2026-12-12).
- **In each later turn Claude loads the skill again before its first command.** A skill's tools run
  unasked only in the turn it is loaded in, by the user or by Claude (Claude Code's skills docs), and
  with the page most turns are later ones: a clip done, a question from the page. A permission
  question waiting in the chat stalls the page where the user is not looking (TRIALS.md), and its
  "don't ask again" covers only that exact command. Loading the skill asks once, with a "don't ask
  again" of its own; the page says when Claude has gone quiet, in case a question waits anyway.
- **A burst is picked by one of its photos, dragged into the chat.** Putting the wanted bursts in a
  folder meant dragging photos in Finder, which on the same disk moves the originals out of their
  folder. One photo per burst needs no copying and is how a photographer already points at a
  picture; `bursts.py list --with` and `make.py PHOTO` find the burst around it. Dragged into the
  chat, a file or folder becomes its full path, nothing uploaded or moved (the fresh-account test);
  Option-Command-C, said before, was a shortcut the owner did not know, and `@` reaches only Claude
  Code's work folder (the owner, 2026-12-12).
- **The user sees the photos Claude reads** (every photo on the page; Claude reads them as a sheet),
  so "these three kites" means the same birds to both, and the species can be checked by eye. The check's sheet
  shows the bird large, cut from the full-size frames where it is cut or missed and through the
  rest, then every frame small: every frame shrunk to 390 px left the 4K owl a few pixels, too
  small to check anything (the owner, 2026-12). A frame where the detector missed the bird gets no
  box and no "no bird", as the owl was there in all six: a box placed where it was nearby marked
  the wrong place once the camera had moved.
- **setup.sh and run.sh are plain sh.** On a Mac without Apple's developer tools, `python3` pops up
  an installer before anything is explained. run.sh finds the uv setup.sh installed, so the
  conversation that installed it carries on, and every script puts Bird2Clip's bin first on its
  PATH (`_tools.py`), so the ffmpeg it uses is ours whatever else the Mac has.
- **Progress on the page, not in messages.** A burst takes minutes, and the app shows only a
  running command. Claude cannot speak while a command runs, and checking on it would cost a model
  call each time, so make.py keeps its progress up to date (each step, a bar, about how long is left)
  for the page to show, and sends a Mac notification when a clip is ready; while a burst is developed
  and no photo is done yet, it names what it is doing, as nearly a minute at 0 read as stuck (the
  owner, 2026-12). v0.4 wrote a page of its own for this; the workbench shows it, so it went.
- **A page that won't open is an error, not a way round it** (the owner, 2026-12-07: "no need for a
  fallback: if it breaks, it is an error to fix"). The settings menu in the chat and the old progress page stayed as a
  fallback while the page was new; two ways to do one thing drift apart, and the fallback would hide
  the failure. The check says so; Claude says it plainly and offers to report it.
- **The page is the workbench, served by a small web server on the user's own Mac; the chat stays
  for handing over files and talking** (decided with the owner, 2026-12-07). After the files go in,
  the page holds the photos with the clip's frame drawn on them, the problems, every setting with
  every option, Start, the progress, the clip played, and "change and make again"; Start begins the
  clip at once, and Claude hears of it through a command it waits on in the background. Why: the
  user's switching between chat and page, and a menu of many defaults is what a page does well and a
  chat badly. A page alone cannot reach the conversation: Claude hears only what is typed and what
  its own commands print, and a browser lets a page neither write files nor run programs. The app's
  own pages (Artifacts) live on claude.ai, so the photos would be uploaded, and cannot answer into the
  conversation either. It runs only for this Mac (127.0.0.1), for a page opened from its link or a
  command holding its token, and takes only the choices it offers, never a path or a command:
  Claude's part (where the clip goes, the bird) comes in a file.
- **The page is an editing tool, not a chat** (the owner, on its first version: "still looks like a
  chat, not a photography tool"): dark and neutral, as a photo editor is, so colour reads true; the
  clips on the left, the photo in the middle with the clip's frame on it, every frame below, short
  controls on the right with the chosen one's whole phrase under it. The frame drawn is the one
  follow.py will take, worked out on the check's photos (a burst; a video's is rough and says so).
- **Words in the chat, choices on the page; no text box on the page.** A reply would land in the
  chat, Claude's permission prompts show only there, and a page sending free text to an agent that
  runs commands would break "choices only, never a command". The page says whether Claude is
  listening, so a user's words never go unheard unknowingly. Nothing is confirmed in the chat: not
  the start ("reply OK"), not the bird ("Snail Kite?"), not a point: the page has the button, the
  name to change and the photo to click (the owner, 2026-12-07: "there is a page, so why confirm
  in the chat?"). "Start" or "stop" typed anyway is done, never invited: refusing a clear request reads
  as broken, and the page shows the one state.
- **The page says "AI", and names the model beside whether it hears** ("AI online · Claude Opus
  5.5"), as Claude reports it when it puts a clip on the page; in the chat Claude says "I" (the owner,
  2026-12-07). "AI fill" stays: it is AI too, and the label is there to say "not as shot". Whether it
  hears is one of three: online, busy (what you ask waits), offline with "check the chat" (most often
  a permission question waits there, or the chat is closed).
- **Each clip says which of four steps it is at** (check, set up, make, the clip) above its photo, and
  in one line what to do now; the clip list uses the same words (the owner, 2026-12-07: "can the user tell
  clearly which step they are at?"). The steps of making stay listed below the bar. Every text is at least 13 px and
  4.5:1 against what it sits on, held by a test: the first workbench had 11 px labels and a grey at
  3.3:1.
- **Four camera framings, named by what moves:** Follow (跟拍), Bird centred (鸟居中), Tripod (三脚架),
  Your pan (保留运镜), each with a line "In the picture: …" under it. Names from what editing tools and
  film call them (Premiere's "smooth motion", Final Cut's tripod mode, 跟镜头 / 固定镜头); the first
  names left "follow" and "body centred", "the camera's pan" and "as shot" hard to tell apart (the
  owner). "As shot" went into "Your pan": they differ only in the shake, and no one keeps shake on
  purpose; where it can't be taken out, it comes out as shot anyway (below).
- **What a choice can't deliver is said before making, not after** (the owner, 2026-12-07: "as shot is the
  same as can't do it: say so before making"). Your pan over water or plain sky: the camera's movement can't be
  told from the scene's, so the shake stays. The check measures it before making, as follow.py does,
  on frames in a row (a video) or the photos (a burst), and the page asks first, alone: don't make it
  (the default) or make it as shot. On the owl the measure agreed (0 % far apart; made: pan kept,
  jerk 0.0 px) and on the flock over surf (34 %; made: as shot), TRIALS.md.
- **A click on the bird calibrates any framing, in any photo** (the owner: "it needn't all be right, but can
  the user get a chance to correct it?"): held still, the frame is centred where they clicked; followed, the clicked
  bird is the one followed (the detector picks it there and follows it both ways); their own pan, the
  frame moves there. The check runs again from it, and the frame drawn on every photo moves, so the
  user sees the result before making. Dragging the frame itself is later (ROADMAP.md). The photo says to
  click on the bird and dims, shows at once that it is checking again, and the pick can be undone.
- **A click says which bird; its extent is the detector's** (the owner, 2026-12-12: "a bird is an area,
  not a point"). The click is taken only on a bird found within half its size of it; that bird's
  box is drawn in pink, named "your bird", and the clip is set from its middle, not from the spot
  clicked (a click on the head no longer moves a held frame half a bird off). Before, a click where the
  detector found nothing went back to the bird found by itself, and a click near a missed bird took the
  nearest other one however far: both unsaid. Now, with nothing found there, held still and the
  camera's pan are set where clicked, and following waits for a click in a clearer photo or the pick
  undone, and says so. A box dragged round the bird was not chosen: fiddly on a small bird, it gives the
  extent in one photo only, and following a bird the detector can't see needs a tracker of its own
  (ROADMAP.md).
- **A shape changed is checked again for it,** on the page or in the offer, the user's choices and the
  bird's place kept. The check measures the frame for one shape: the fresh-account test's osprey was
  checked at 4:3 and set at 9:16, where its spread wings were wider than the frame in 8 of 18 photos,
  and nothing was said before making.
- **Slow motion carries over between bursts only** (the owner): a burst is a second or two, a video
  many times its frames, so a burst's choice carried into a video would turn a quick clip into a long
  run nobody asked for. The camera framing never carries over: it belongs to the bird. The page sets
  last choices itself; the check's "last time" line once told Claude to pass them in the offer, and
  so carried Bird centred and 2x slow motion from a kite burst to an owl video (fresh-account test,
  2026-12-11): Claude now passes none.
- **With the chat closed, the page still makes a clip, and says the AI hasn't looked at it.** The page
  runs on for up to 30 minutes; blocking it would strand a user who closed the chat by mistake. The
  automatic checks run either way; what is missing is Claude's look at the made frames (it catches
  see-through wings the judge passes) and its report, so the version says that.
- **A page closed is opened again by the next check.** It is the place the work is done, so closing it
  is most likely a slip; it says when it closes, and a page silent for half an hour counts as closed.
- **What Claude adds shows on the page, and changes nothing by itself.** A request is set and said
  back in the user's words; unclear, one question with choices; not a setting, "Bird2Clip doesn't do
  this" and a one-off, marked unchecked. Claude's own idea is a suggestion beside its setting, taken
  only by the user's click; what it saw is a note pinned to the photo or moment. Why: the user stays
  in control, and can tell what was measured from what Claude judged.
- **The page asks Claude only where the answer leads to a choice:** why a problem (answered under it),
  settings to suggest. Each is a model call over the whole conversation, so buttons, not a box. "Ask AI
  about this photo" went (the owner, 2026-12-12): it sent which photo but not what for, so Claude
  described it ("good for a cover") and nothing followed, and the owner did not know when to use it.
- **Photos are marked on the page; what to do with them is said in the chat.** The mark says which
  photos, the user's words what for, so Claude's answer can lead somewhere; no photo numbers to learn
  (the owner did not know the small photos had them). A mark wakes no one: Claude reads the marks when
  the user speaks of "these", names the photos it used, and clears them once it has acted (its answer
  stays pinned to the photo). Marks belong to their clip. Marking a moment of the made clip, with "use
  the real frame here", is next (ROADMAP.md): it needs a new step in making.
- **What Claude did badly by hand became controls:** a start and an end on the filmstrip, a click on
  the bird (the check runs again there), the bird from eBird's list, Stop. Each is surer than a guess
  read off a grid, and costs no model call. The timeline of a made clip only shows where each frame
  came from (real, AI fill, repeated: why, on pointing at it); it changes nothing.
- **A new conversation starts with /bird2clip, once; the conversation that installed it goes on
  to the clips, and a new one is suggested after 3 clips.** v0.4.0's first-time message said both
  "paste it here" and "start a new conversation": the owner read it as contradictory and stayed, and
  someone new should not need a step more (the owner, 2026-12-07). It costs little: that
  conversation read 93 k tokens once installed, where a fresh one starts at 77 k before the skill. The outside tester typed /bird2clip three times, unsure whether each
  clip needed it. A RAW alone, with no words, did not open Bird2Clip in a new conversation (TRIALS.md);
  words did, but which words is a guess, and a tool has one way in: the command, typed once at the
  start, which always opens it (the owner, 2026-12); typed again later, it only reloads the skill.
  Each model call reads the whole conversation: 90 k
  tokens once installed, 15-25 k more per clip, 183 k by the fourth clip.
- **What Bird2Clip can't do is said, and done by hand only on a yes, the file named -unchecked.** The
  outside test's osprey, smoothed by hand, dissolved the wings and let broken frames through: by hand,
  the checks that make a clip trustworthy don't run, and the name keeps that with the file. The user
  hears what it costs, not how it was made: to them, the tool and Claude by hand are both Claude
  (the owner, 2026-12). The name is in English for every user, as file names are.
- **Claude Code's work folder: the one holding the photos.** Reading outside it asks each time, or
  is refused; the photos are only read, and make.py refuses to write inside a source folder.

## The front page (README and guide)

- **Named Bird2Clip, in both languages.** It says what it does, nothing else uses the name, and one
  name is easier to pass around in RedNote posts and WeChat groups than two. The old Chinese name
  (鸟片短视频) read awkwardly.
- **Written for a hobbyist bird photographer who knows Claude but not code.** Photographers' words
  first; tool names only in the README's Development section and credits; measured numbers kept, in plain terms.
- **The READMEs are the front page for everyone; the guide holds the rest.** Most who reach GitHub
  follow a link from a post, and the projects they know, the bird-photo tools among them (SuperPicky,
  PlumeLens, Project Kestrel), open with what it does, a picture, how to get it and what it runs on,
  and keep development for the end. A page that opens by saying whom it is for loses them. So: what
  Bird2Clip is (a Claude skill, free and open source), the clips, the install, the cameras, privacy
  as photographers fear for it (originals, nest sites), then Development. The guide, published with
  each release, has the examples, every setting and the questions. What is needed is said once,
  plainly; Claude's plans and regions are Claude's to explain. Nothing is written for an agent: the
  install line points at install.txt, a copy cloned from main is offered the release at its next
  conversation (setup.sh counts it older), and Claude answers which cameras work from SKILL.md. (The
  owner, 2026-12-14, replacing "the READMEs are for developers".)
- **Chinese written for Chinese readers, not translated:** the words bird photographers use (飞版,
  原片), Apple's own Chinese names (搭载 Apple 芯片的 Mac), terms.md's words for what the page shows.
- **Every photo and video shown carries a visible "© 2026 Zhimeng Luo"** and copyright metadata.
- **The guide is light, dark only when the device is.** Dark reads as a pro tool to people who don't
  live in Lightroom; the page's job is to explain, not to edit photos.
- **The hero is two tiles, one per aim** (a shaky video, a RAW burst), each one loop that plays the
  before, then the after: both aims seen in two seconds, no click, and it works as a README image.
- **The hero is rebuilt whenever the look changes, from the masters, in one encode** (`dev/hero.py`):
  the after is a clip make.py makes today, never an old delivery. Drawn for a 2x screen; each WebP
  frame encoded whole (an animation encoder left 16 px blocks in the sky). The first hero showed a
  kite from before the dark-bird lift, after four lossy encodes, at half the screen's pixels.
- **The RAW before/after is a drag slider,** as photo tools show it: the same spot, before and
  after, under one finger.
- **Platforms by language:** the English pages name Instagram, TikTok and YouTube Shorts; the Chinese
  pages name 小红书 and 视频号. Neither puts a platform in the title: the clips suit any app.
- **Code tab, Local, is the only mode named.** Chat, claude.ai and Cowork can't reach the photos or
  run the tools (Cowork runs a Linux VM without the Mac's GPU).
- **The guide says each thing once, as what Bird2Clip does.** No answer to a doubt nobody raised
  ("nothing else changes the picture", "real clips", "you post it yourself"), no other tool named or
  hedged against, no example chat beside the steps and the picture of the page, the settings table
  folded (the page shows them). At 9.5 screens it said "no editor" four times and the music twice;
  the owner read it as long and defensive. Now about 6.5.
- **The hero opens with the name, then what Bird2Clip is** (the clip maker for bird photographers),
  then what it does. "把拍鸟视频和 RAW 连拍，做成稳定、流畅的短片" said only the last: the owner asked whether it
  was a title at all, and then why the name was not in it (2026-12-15). A product everyone knows can open
  with a slogan; a new one is found again, and passed on, by its name, as the README and the preview do.
- **That line does not say AI; the features do, where it works** (AI frame fill, AI denoise, the AI's
  suggestions). Bird photographers are wary of AI-made pictures, and "AI clip maker" reads as clips the
  AI made, when the bird and the footage are theirs; it is all a shared preview says besides the name
  (the owner, 2026-12-15). In Chinese a clip is 视频, the finished one 成片: 短片 is not everyday Chinese.
- **A line under an example fits on one line, and selling lines carry no measured numbers.** "51 real
  frames + 72 made by AI" asked more than it said: which frames, made why; and when a fresh run measured
  the owl's drift at 4.5 px against the guide's "under 3 px in 12 s", the owner: 数字不重要 (2026-12-15).
  The numbers stay in each clip's report and TRIALS.md, where a new run may change them.
- **Five features, each a name, one line and a picture of it, in one section; the READMEs list the same
  five.** They are what the photographer gets. A "features" grid and an "examples" section had named the
  same things differently, and neither said what Bird2Clip does: "It knows the bird" is how, not what;
  "checked before and after" is how a result is kept right, so it went into AI frame fill and the steps.
  The names are what photo apps call such things (a known word, a word or two before it: 智能跟拍, AI 补帧),
  all of one form; the owner chose them (2026-12-15).
- **The steps say who does each: you, the AI, automatic; the hero says it once: AI 当参谋，决定权在你.** What
  sets Bird2Clip apart is not a feature but how a clip is made: fixed tools in fixed steps, every clip
  checked, and an AI that advises within the page's settings while the user decides (the owner,
  2026-12-15, after a post about an AI writing its own photo processing). It had been in three places,
  each a part: Chat and tweak as a sixth feature, the steps, a section of settings. A section of its own
  read as more to read, one line as too little; so the steps carry it, a label on each, with Chat and
  tweak in step 3 and every setting folded under the steps. After them, across both columns and ↻ for a
  number, another version when the first isn't right: the AI looks each version over, the user changes
  it, every version stays on the page (the owner asked how the steps go on after a first version).
- **Each step a title and two or three short lines; no Mac folder or app named in the steps.** Each step
  had been a paragraph of sub-steps in a row, with names in two languages (Finder（访达）, Movies（影片）,
  AirDrop（隔空投送）); the owner would not read it. Claude names those in the chat when they come up.
- **Every example card the same size, its two halves the same shape: two 3:4 tiles, or the slider as
  large as two.** They had been three shapes and four heights (a 3:2 camera frame beside a 3:4 clip); the
  owner saw no reason for it and found it hard to look at. 3:4, as the follow's clip and the owl are; a
  3:2 camera frame shown whole over a blurred fill, as in the hero.
- **Chinese lines break between phrases.** Chinese may break between any two characters, which left
  lines of one word (短片。, 作。) and words split across lines; the page marks a break after each
  punctuation mark and keeps the rest together, in Safari and Chrome alike.
- **The icon is a bird in the clip's frame**, the frame the page draws around the bird and the clip is
  cut to. The first, drawn freehand, read as nothing the owner could name.

## Tests and docs

- **Proof follows what a result depends on, not who reads it.** A made-up clip proves what the code
  alone decides, but has no bird and copies no camera's ways: a Canon 40 fps burst was read as 30;
  Fuji and OM carry no sub-second time. A made-up clip with a location tag found the tag reaching
  the finished clip in one 20 s run.
- **Docs are made right without copies.** Changing the docs with the code proves only that nothing
  was forgotten; a doc that says what the code gives, or a command that is run, cannot be quietly wrong.
- **Each thing is written once.** The colour defaults were in six files; changing one meant finding
  the others. Ten-word copies between the docs were few (eight), so a check can hold the line.
- **No timings in the docs.** Times measured on one Mac are wrong on another, and SKILL.md said both
  5 and 6 s a frame; the progress page already corrects its estimate from the measured speed.
- **Checks before text; every-time rules where they are always read.** Of 13 sessions that made
  clips, 5 opened talk.md or zh.md, 1 lessons.md, none chain.md; the skill's text is about 4 % of a
  burst job's tokens.
- **Users install the latest GitHub Release; main is the default branch and GitHub is for
  developers.** Install lines had pointed at main, so every push reached users at once. A release
  branch as GitHub's default kept the front page equal to what users get, but made the working
  branch a side one, unusual, with a pull-request prompt after every push and a merge button that
  would bypass the release checks. Photographers come through the guide page, published from each
  release, or the README's install line, which points at the release too.
  `releases/latest/download/` is a fixed address that always serves the newest release.
- **The owner says when to release; the agent proposes it.** CI proves only what the code alone
  decides, and the release script can see that a run was logged, not whether it went well, nor
  whether a piece of work is finished. Proposing at the end of each piece means nobody has to
  remember, and a fix that hurts users waiting is seen.
- **Each release is published on GitHub's Releases page, with notes for users.** v0.2.0 went out
  as a tag alone, and the page still showed 0.1.0 as Latest: a visitor would take that as the
  version they get.
- **The notes come from CHANGELOG.md, whose entries are written with the change and ranked then.**
  From itemeval: an entry in the same commit, and a release that only takes what was recorded.
  itemeval keeps an exhaustive changelog and writes curated highlights at release; here the
  curation happens as each entry is written (New, Fixed, or Small, which only counts), so the
  notes are the entries word for word. At release a one-sentence summary says what matters most,
  and New and Fixed are put in order of importance, as the order written is not the order that
  matters; the release script checks the entries are unchanged.
- **A minor release leads with what it is for: one Headline entry, with a picture.** The v0.5.0
  notes first listed the new page as one of three equal New entries, beside two of its own details,
  and the owner found no point in them: ranking orders entries, it doesn't lift one above the rest.
  Work with one goal writes it when it begins; small changes gathered over time get one at the
  release proposal (the one users notice most, or what they add up to), so it never has to be
  made up early. Either way `cut` and the release refuse a vX.Y.0 without one, so the choice is
  made, and `preview` shows the owner the notes before anything moves. The notes open with it, its
  title the summary in bold, and list the New entries after it as its pieces. The title names what
  a user sees first after updating, as they will see it: the owner chose 全新网页界面, the new UI,
  over a 25-character sentence of what the page does (每条片子现在都在浏览器的网页上设置、制作和播放),
  which stressed nothing either. Its length is checked; what it says is judgment, in CLAUDE.md.
- **A clip's working files go when the page's server stops, and only those.** They sit in the
  conversation's temporary folder, which only a restart clears, and Macs go weeks without one: five
  test conversations had left 0.2-0.8 GB each, a RAW burst 1-2 GB, and the owner's Mac filled up.
  Deleted then, not after each clip, so a remake right after is no slower. Only names make.py
  writes (`SCRATCH` in bench.py), only in a folder holding its clip.json, never through a link,
  never a clip's output or source, and not while a step is still ending; check/ stays, as the
  page's photos are links into it. Anything else is left for the restart.
- **Claude offers each update, at a conversation's start; nothing updates by itself.** Users had no
  way to learn a new version was out short of revisiting the guide, and the notes sat on GitHub. The
  offer has to ship in the version users install, or they never hear of the next, so it came with
  v0.5.0. Each release publishes latest.txt (its version and title, `changelog.py latest`); an
  installed copy reads it at most every 12 hours, sends nothing, and says nothing when GitHub can't
  be reached. One question per version, its headline's title in it; a no is kept. On a yes the new
  copy is unpacked beside the old and put in its place whole (the install line unpacks over the old,
  leaving what a release removed), the page stopped, never while a clip is made; then the new copy's
  own setup.sh says what is new from its changelog, so the code every old copy runs stays small.
- **The owner tests by hand only what Claude's app and a new account alone can show; Safari's engine
  and an update are tried by the code.** A fresh account takes the owner real time, and most releases
  carry what the self-test, real material and a conversation of Claude's already prove (the owner,
  2026-12-07 and 12-08: "only a few, truly big changes, like the new page now"). "A big change" was
  too loose (is a small step in the flow one?), so CLAUDE.md names the three places only the app
  shows: the hand-overs between the chat, the page and macOS, a new system prompt, the first use.
  Inside the chat or the page, however large, is proven here, with screenshots to the owner when the
  page looks different. Safari, most users' browser, runs another engine than the Chrome the checks used: the
  self-test opens the page in WebKit (its pass, the clip playing, the close it reports), so the owner
  doesn't. An update depends on code already
  out there, the last release's setup.sh, so the self-test of the new code can't prove it:
  `dev/upgrade.sh` runs that release's own copy, installed in a made-up home, against the new
  bundle before anything is published, and the release stops if it doesn't offer it, take it and
  keep the settings.
- **Version numbers are chosen at release, not planned.** Users never choose one; a number serves
  the trial log, a report and what changed between releases, and none of these needs the next number
  early. A planned number is one more thing to keep in step with the ROADMAP, and holds a fix back
  for a milestone. The installed copy reads its own from VERSION, which GitHub fills from the tag
  as it packs the release, so nothing is kept in step by hand.
- **CI runs the light checks on every push.** The commit hook is turned on per clone and can be
  skipped: a commit from another Mac, a cloud session, GitHub's web editor or a contributor would
  pass unchecked. The detector and real material stay off CI: too heavy there, or not possible.
- **A commit runs only the tests its change reaches, on what it commits; a release runs them all.**
  A change to the docs or the guide had waited about 35 s for a clip to be made. What each group
  reaches is read from the scripts every run, so no list goes stale; the whole clip reaches what
  its last run actually ran, as a change to a burst script had made a video clip that never runs
  it. The hook tests a copy of the committed files, as the folder can hold changes not committed,
  and does not repeat a pass for the same bytes, as the agent tests before it commits. Testing at
  push instead would leave the commits between untested, and one of them may be reverted to.
- **No blinded A/B/C trial of the instructions.** Three runs a condition show only a large
  difference, and the rules that matter most guard rare accidents a few runs never meet: those are
  made code instead.
