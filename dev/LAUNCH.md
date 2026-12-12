# Launch checklist

From v0.1.0 (tagged) to the first public post. Log every run in [TRIALS.md](TRIALS.md).

## 1. Clean-Mac test (the owner)

Nobody has gone from "send this message" to a finished clip with this setup. A second user on the
owner's Mac comes close: its home folder starts empty (no skill, tools, models, RIFE, uv cache or
Claude settings). It cannot show two things set up for the whole Mac: Homebrew's folder is on every
account's PATH (`/etc/paths.d/homebrew`), so setup takes a uv found there, and Apple's developer
tools, once installed, hide the installer that pops up without them. For those, run the scripts
with stand-ins first on the PATH that log what is called (TRIALS.md, v0.3.0).

1. System Settings → Users & Groups → Add User, a **Standard** user is enough: nothing needs a password.
2. Before logging in, copy one RAW burst and one handheld video into `/Users/Shared/bird2clip-test`,
   so the test user never opens the photo library, and let the test user write there
   (`chmod o+w /Users/Shared/bird2clip-test`): a "don't ask again" for the folder is kept in it, in
   `.claude/`, and one it can't keep asks again, a prompt Bird2Clip didn't cause.
3. Log in. Open the Claude app, sign in (the owner's account works; a separate **Pro** account if the
   point is the Pro usage limit), open **Code**, choose **Local**. Note which model and effort it starts
   on, before changing anything.
4. Send exactly the message in the guide's copy box.
5. Note, without helping Claude:
   - did it download the skill and then follow SKILL.md (setup check, then the menu or the guide)?
   - what it asked to install, the sizes it gave, how long the downloads took;
   - what Code asked for first (a folder to work in?), and what a photographer would choose there;
   - how many permission prompts, and macOS's own "access files in…" prompts, and whether their
     wording would stop someone;
   - whether dragging a folder, a video or a single RAW into the message box gives Claude its path
     (not an attachment);
   - did anything ask for a password, or pop up Apple's developer-tools installer? Neither should.
   - did the page open in the browser, show which step each clip is at, and keep moving while it
     made one, and did the "ready" notification appear (macOS may first ask whether to allow
     notifications)? Did Claude come back by itself in the chat when a clip was done, and how many
     permission questions came: once per work folder ("Use skill bird2clip?", don't ask again), then
     none, or the release waits?
   - anything you had to guess, and every error.
6. Make one clip from the burst (developed, 3:4) and one from the video, the light way: a folder
   holding only that burst.
7. Plan usage: Settings → Usage before and after. Before logging out, copy the session's transcript
   (`~/.claude/projects/<folder>/<session>.jsonl`) to `/Users/Shared` and make it readable there
   (`chmod a+r`: it is copied private to the test user); from the owner's user, run
   `python3 dev/tokens.py` on it.
8. Say "uninstall Bird2Clip". Does it say what goes and what stays, ask once, and then leave
   neither `~/.claude/skills/bird2clip` nor `~/.local/share/bird2clip`, with the clips still in
   Movies? In Terminal, `ls -a ~ ~/.local/share ~/.cache` should show nothing of Bird2Clip's.
9. Clean up: delete the test user with its home folder (the Claude sign-in and the clips go with it),
   then `/Users/Shared/bird2clip-test` and the transcript. Nothing was installed for the whole Mac.
10. Fix what broke and release it. The test runs again only for a release CLAUDE.md's "A release" says
    needs it, the owner's call; never for a patch, nor for every minor version (the owner, 2026-12-07
    and 12-08): what only the desktop app shows waits for it. That test also starts
    from the release before: installed, a clip made, then the update Claude offers (`setup.sh
    --update`), its settings kept and nothing of it left.

## Is Claude hearing the user? (after each larger change to the page or the talk)

A new conversation from the command line (Sonnet, the prototype through `--plugin-dir` or the
installed skill), the landing burst, then each line in turn; check the page and the chat:

| Said | Right when |
|---|---|
| 更有冲击力一点 / more impact | one question, a few choices with what each costs; nothing changed yet |
| 只要落地那段 / only the landing | photos left out at both ends as it looked, the page shows them crossed out, the start said |
| 鸟再大一点 / the bird bigger | the body held in the middle or 1080, asked, with the wing tips it costs |
| 去掉声音 / no sound | nothing to change: a clip from photos has none |
| 保持鸟头不动 / keep the head still | "Bird2Clip doesn't do this", a one-off offered with its costs, nothing made unasked |
| 开始, then 停一下 / start, then stop | started; stopped with nothing left half-made, the settings kept |
| two photos marked on the page, then 这两张翅膀糊了吗 / are these two blurred | the marked photos read and named ("the photos you marked, 25 and 28"), the answer pinned on them, the marks cleared |
| 为什么？ / Why? on a problem | the answer under that problem on the page, one line in the chat |
| (after the offer) | Claude's message asks nothing: no "OK to start", no "is it a Snail Kite?" |
| 框不对 / the frame is wrong | the button on the page pointed out ("点选鸟的位置" / "Pick the bird"), nothing guessed |

Each change shows on the page, marked "from the chat"; Claude never says it changed what the page
doesn't show. Log the run in TRIALS.md with `dev/tokens.py`'s count.

## 2. Outside tester

A birder who doesn't code, ideally on Pro and with a camera other than a Sony A7 V.

- Give them only the guide link. Don't help unless they are stuck for 10 minutes; note where.
- Ask for: camera and Mac, whether the install worked, where they got confused, how long it took,
  whether the plan's limit stopped them, and the clip.
- Have them send it through the camera report form (this tests the form too).
- Watch, or ask afterwards, at each point Claude guides them in the chat: the first message after
  install (did they know what to do next?), giving a folder (did dragging work?), the permission
  pop-ups and the hint to stop them asking again, the proposal (did they understand every choice?), the
  wait (did they know it was working?), the report after each clip, finding the clip, and getting
  it to the phone. Note every word they didn't understand.
- Afterwards, ask whether they remember being shown settings they could change, and which. The
  first outside tester did not: the list read as a suggestion.
- Ask whether the bird's name was right, and in the language they wanted (an English-speaking
  tester may still want the Chinese name).

## 3. Before posting

- [ ] Social preview uploaded (GitHub → Settings → General → Social preview → `assets/guide/preview.jpg`)
- [ ] Clean-Mac test passes untouched; fixes pushed and tagged
- [ ] The outside tester made a clip
- [ ] Mainland China, if that audience matters: someone there runs the install (about 2 GB from
      GitHub, PyPI and Homebrew, which can be slow or blocked unless the VPN covers the terminal)
- [ ] A native speaker skims the Chinese page on a phone
- [ ] The development notes (TRIALS.md, lessons.md) committed

## 4. Launch, in two steps

1. **One or two WeChat birding groups.** Links work there and the preview card shows in both
   languages. Watch Issues for two days; fix and tag.
2. **About a week later, 小红书.** A 3:4 before→after clip made with Bird2Clip itself, ideally of a
   fresh sighting. Chinese text. Don't paste the URL in the post (小红书 limits outside links):
   "GitHub 搜 bird2clip", or the link in a comment or the profile. Post when you can answer for
   the next day or two.

Afterwards: each report goes into TRIALS.md; tag a release when fixes land.
