title: I built a whole app from my phone
date: 2026-12-12
description: No computer, no Android Studio, no emulator. How Novila was built, from the first line of code to Google Play, with nothing but a phone.
---
Novila is on Google Play. Every line of code, every test and every release was started from my phone. I have not
opened Android Studio once for Novila, and the app has never run in an emulator. This is the story of how that worked,
and why it worked better than I expected.

## Why from a phone?

Three reasons, and all three are true.

- **The app didn't exist.** I wanted something that ties sleep, training and food together, and is kind about it: no
  streaks that break, no red zeros, no scores that drop. I couldn't find it, so I built it.
- **I was curious.** I have worked as a developer for a long time, and I wanted to know how far AI coding really gets you
  when a phone is your only tool.
- **It was what I had.** No computer to sit at, but a phone that is always with me.

One thing, to avoid a misunderstanding: AI is the tool I build *with*. The app itself has no AI. Every piece of advice in
Novila comes from fixed, tested rules on the phone, and the app always says why.

## What a day looks like

I tell Claude Code what I want: "Today shouldn't show a zero before anything is logged", or "add an exercise for the
core". A session in the cloud fetches the code, reads the rules for that part of the app, makes the change, runs the
tests and opens a pull request. I read, ask, request changes and decide.

As an experienced developer, that was the big shift. My job moved from writing code to deciding what gets built, how it
should feel and when it is done. The keyboard was never the bottleneck. Clarity was.

## The hard part: everything has to happen in the cloud

Without a computer there is no emulator, no `adb` and no button that says "run". Every proof that something works has
to be made somewhere else and come back to the phone.

- **A receipt, not a promise.** A script builds the app and runs the tests in a cloud session, and writes a receipt that
  belongs to exactly that version of the code. Nothing counts as done without a receipt that holds.
- **Screens as pictures.** Every screen in the app has a preview that the tests render to a screenshot. When the look
  changes, the difference shows as a picture, and I look at it on my phone.
- **Our own build pool.** When GitHub's usual builds weren't enough, we built a pool of cloud sessions that verify each
  other's changes, run them in order and merge what is green. When more power is needed, there is a build machine of
  our own in a virtual machine.
- **iPhone too.** Most of Novila is code shared with iOS. The iPhone app is built on Macs in the cloud and runs in a
  simulator there, and I see the result on my phone.

It took time to get in place. But once it was, it felt safer than building locally, because nothing relied on "it works
on my machine".

## Order is everything

An AI that writes code does what you ask, not what you mean. That's why Novila has a lot written about itself: what the
app believes in, a rule file for each part of the app, a description of every feature and a single list of what gets
built next.

The most important rule is called the ladder: when a new kind of mistake shows up, it is fixed *and made impossible* in
the same change. First with types in the code, then with lint rules, then with architecture tests. A rule in prose is the
last resort. So the same mistake is never made twice, whichever session writes the code.

## What went fastest

The first pull request was opened on 14 October 2026. A closed test on Google Play started on 17 November, and in
December Novila went public.

- Around 690 pull requests, nearly all of them merged.
- About 160,000 lines of Kotlin, in 8 feature parts and 25 core modules.
- Hundreds of test files and a screenshot for every preview.

The calendar says two months, but that isn't two months of work. The time I actually put in is remarkably short. A lot
happened while I was doing other things, and I came back to a finished pull request to read.

![The Today tab in Novila](screens/today.webp)

## What I take with me

The phone was never the limit. What decides it is how clearly you can say what you want, and how well you guard against
your own mistakes. The same goes for health, by the way: small steps, clear rules and kindness to yourself go a long
way.

Novila is free on [Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=en). Your data stays on your
phone.
