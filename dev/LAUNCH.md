# Launch checklist

From v0.1.0 (tagged) to the first public post. Log every run in [TRIALS.md](TRIALS.md).

## 1. Clean-Mac test (the owner)

Nobody has gone from "send this message" to a finished clip on a Mac without the tools installed.

1. System Settings → Users & Groups → Add User, as an **Administrator** (Homebrew needs one). Log in.
2. Install the Claude desktop app, sign in with a **Pro** account if possible, open **Code**, choose **Local**.
3. Send exactly what the guide says: `Install Bird2Clip from github.com/luozm/bird2clip`.
4. Note, without helping Claude:
   - did it download the skill and then follow SKILL.md (setup check, then the menu or the guide)?
   - with no Homebrew: did Claude show the brew.sh line for you to run, never asking for the password?
   - what it asked to install, the sizes it gave, how long the downloads took;
   - anything you had to guess, and every error.
5. Make one clip from one RAW burst (developed, 3:4) and one from a handheld video.
6. Plan usage: Settings → Usage before and after. Then `python3 dev/tokens.py` on the session's
   transcript (`~/.claude/projects/<folder>/<session>.jsonl`) to see which steps cost most.
7. Fix what broke, push, tag a patch release, run again until it goes through untouched.

## 2. Outside tester

A birder who doesn't code, ideally on Pro and with a camera other than a Sony A7 V.

- Give them only the guide link. Don't help unless they are stuck for 10 minutes; note where.
- Ask for: camera and Mac, whether the install worked, where they got confused, how long it took,
  whether the plan's limit stopped them, and the clip.
- Have them send it through the camera report form (this tests the form too).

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
