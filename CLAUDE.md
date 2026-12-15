# Working on this skill

[SKILL.md](SKILL.md) is what a photographer's agent reads. This file is for changing the skill.
Write only to the scratchpad and the output folder, never beside a source file.

## Where things live

Each thing is written once, in its place: a copy drifts. `python3 dev/checkdocs.py` fails on a
passage found in two docs, and on a change to an old line of TRIALS.md or of a released version
in CHANGELOG.md.

- Here: what to do when changing the skill.
- [dev/PRODUCT.md](dev/PRODUCT.md): the boundaries.
- [dev/DECISIONS.md](dev/DECISIONS.md): why things are as they are, one choice and its reason per
  entry, changed when the choice changes; no steps. The numbers behind them: [references/lessons.md](references/lessons.md).
- [dev/TRIALS.md](dev/TRIALS.md): what happened on real runs; it only grows.
- [CHANGELOG.md](CHANGELOG.md): what each release changed for users; the release notes come from it.
- The READMEs: the project's front page on GitHub, for everyone, photographers first and developers
  at the end; CONTRIBUTING.md how to help, SECURITY.md how to report a security problem. The guide
  page, published with each release: the examples, every setting, the questions.
- [dev/ROADMAP.md](dev/ROADMAP.md): what comes next. [dev/TEST-MATERIAL.md](dev/TEST-MATERIAL.md):
  what needs real files, pictures or people.
- The code: what it alone decides (numbers, names, the report), proven by `scripts/selftest.py`.
- For the photographer's agent: SKILL.md what must hold every time, references/ the rest.
- [references/terms.md](references/terms.md): the words users read, per language and screen. The
  owner OKs its rows, not each sentence; the docs check holds every text a user reads to it.

A problem that comes back gets a test or a check, not more text. Text only for judgment.

## A change, from request to commit

1. Say what the photographer gets, in their words. If it moves a boundary in PRODUCT.md, record
   the decision in DECISIONS.md first.
2. Before coding, plan how each promise is proven, by what its result depends on:
   - code logic only: a test on a made-up clip in `scripts/selftest.py`, named for the need it guards;
   - how a camera stores files: a second of real footage per camera (TEST-MATERIAL.md);
   - what is in the picture: real clips (TEST-MATERIAL.md); compare the report's numbers and the sheet;
   - people and machines: a line in [dev/LAUNCH.md](dev/LAUNCH.md) for the next clean-Mac or outside test.
3. Change the code. A number or name lives once, in the code; docs state no timings (the code
   estimates them live); `vendor/` stays unchanged.
4. In the same commit, update what users and their agent read: SKILL.md; references/talk.md and
   zh.md together, in terms.md's words (a new thing users read gets a row there first, and the
   owner's OK); both READMEs and the guide page when the feature shows. Add an entry under
   Unreleased in CHANGELOG.md, chosen by what users notice: **New** (something they can now do, or
   a default that changed) or **Fixed** (a problem they could have hit), each an English line and
   a Chinese one under it; **Small** (they may notice, need not be told), English only. What a
   minor release is for goes under **Headline** (one; the notes open with it), written for a user
   who has just updated: its title, given at release as the summary, names what they see first, as
   they will see it, in a few words (全新网页界面; not a sentence of what it does, nor our name for
   it); its entry says what they now do differently, in the order they meet it; its `picture:`
   shows it. Its pieces go under New. It is written when the work begins, if it has one goal; else
   at the release proposal: the change users notice most, or what the small ones add up to. A change
   users don't get at all (tests, CI, dev/, a refactor) says `Changelog: none (why)` in the commit
   message instead; the hook asks for one or the other. Changed is not right:
   say what the code gives rather than copy it, run every command a doc shows, and read what a doc
   describes against a real run's report (step 5).
5. Prove kinds 2 and 3 on real material and log the run in TRIALS.md.
6. Before committing: `python3 dev/checkdocs.py` and the self-test pass. The commit hook runs both
   on what is being committed, the self-test only for the groups the change reaches, and not again
   for files that already passed: run it while working on the scripts, and the commit reuses the
   pass (once per clone: `git config core.hooksPath dev/hooks`). CI runs them on every push; a
   release runs the whole self-test afresh. No names, places, dates, file names or paths from
   anyone's photos; SKILL.md stays under about 100 lines.

## A release

Users install the latest GitHub Release, never main, and the guide page shows it. The owner says
when; at the end of each piece of work, propose one if it is due, with what it carries, its TRIALS run, and
whether it needs the owner's test in a fresh account: only for what only Claude's app and a new account
show, so only when it changes where the user passes between the chat, the page and the Mac's own windows,
may bring a new system prompt (a permission, a password, an installer), or changes the first use (install,
the first-time message). Not for what stays inside the chat or the page, however large (screenshots to the
owner when the page looks different), nor Safari (the self-test runs WebKit), nor an update (`dev/release.sh`
tries it from the last release). A small one of these may wait for the next such test, the owner's call:
- soon, as the third part up (v0.2.1): a fix for what hurts users (a location shown, no install,
  a source written to or a clip overwritten);
- as the second part up (v0.3.0): finished work users notice (a feature, a default, how Claude talks);
- never for what users don't get (CLAUDE.md, dev/, CI, tests), nor halfway through a piece of work.

With the proposal, show the notes as they would go out: `python3 dev/changelog.py preview v0.2.1
"summary" "摘要"` prints them and changes nothing, after one summary sentence in each language
saying what matters most (in a minor release, the headline's title, as step 4 says); put New and Fixed in order of
importance first, words untouched. On a yes, `cut` with the same words moves Unreleased's entries,
as they are, under the version; `notes v0.2.1` prints them again. Then commit
(`release: v0.2.1`), push, and when CI passes run `sh dev/release.sh v0.2.1`; it checks the entries
are word for word the ones Unreleased held, none added, changed or dropped. It tags main and publishes the release, the notes and the install bundle, and refuses
unless CI passed and, when the scripts, vendor/, SKILL.md or references/ changed since the last
release, TRIALS.md gained a run after the last such change. Both `cut` and the release also refuse
while eBird has newer bird names than `scripts/names.tsv` (`python3 dev/names.py` brings them, with
a Small entry). Strike shipped ROADMAP items; what
shipped when lives in CHANGELOG.md.
