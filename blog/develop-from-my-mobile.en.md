title: I built a whole app from my phone
date: 2026-12-12
description: Developed and tested on the same phone. How Novila was built with Claude, many sessions at once, Hive, Revyl and a verification pipeline of its own.
---
Novila is on Google Play. Every line of code, every test and every release was started from my phone, and it is the same
phone I test the app on. This is the story of how that worked, and why it worked better than I expected.

## Why from a phone?

Three reasons, and all three are true.

- **The app didn't exist.** I wanted something that ties sleep, training and food together, and is kind about it: no
  streaks that break, no red zeros, no scores that drop. I couldn't find it, so I built it.
- **I was curious.** I have worked as a developer for a long time, and I wanted to know how far AI coding really gets you
  when a phone is your only tool.
- **It was what I had.** No computer to sit at, but a phone that is always with me.

One thing, to avoid a misunderstanding: AI is the tool I build *with*. The app itself has no AI. Every piece of advice in
Novila comes from fixed, tested rules on the phone, and the app always says why.

## What an evening looks like

I tell [Claude Code](https://claude.com/product/claude-code) what I want: "Today shouldn't show a zero before anything is logged", or "add an exercise for the
core". A session in the cloud fetches the code, reads the rules for that part of the app, makes the change, runs the
tests and opens a pull request. I read, ask, request changes and decide.

As an experienced developer, that was the big shift. My job moved from writing code to deciding what gets built, how it
should feel and when it is done. The keyboard was never the bottleneck. Clarity was.

## One phone builds and tests

The phone is both my workplace and my test device. I ask for a change, read the pull request, look at the screens and
then install the test build on the same phone to feel what it is actually like to use. Development and testing happen in
the same place, seconds apart.

What makes that possible is that everything heavy happens somewhere else, in a few tools that work together:

- **[Claude Code](https://claude.com/product/claude-code), in many sessions at once.** Each session in the cloud has one task: a feature, a fix, a text. Several
  sessions work in parallel on their own branches, and I move between them on my phone.
- **A verification pipeline of our own.** A script builds the app and runs the tests, and writes a receipt that belongs
  to exactly that version of the code. Nothing counts as done without a receipt that holds. Every screen is also
  rendered to a screenshot, so a change in the look shows as a picture.
- **A pool that verifies.** A supervising session takes branches from the others, has warm verifier sessions build and
  test them in order, has one session review the look, and merges what is green.
- **[Hive](https://hive.codes).** A place where agents split a bigger job into parallel pieces, each on its own machine and its own branch.
  Hive's machines also build Novila when GitHub's usual builds aren't enough.
- **[Revyl](https://revyl.com).** Most of Novila is code shared with iOS. The iPhone app is built on Revyl's Macs in the cloud and runs there,
  and I drive it and watch it from my phone.

It took time to get the pipeline in place. But once it was, it felt safer than building locally, because nothing relied
on "it works on my machine".

## Order is everything

An AI that writes code does what you ask, not what you mean. That's why Novila has a lot written about itself: what the
app believes in, a rule file for each part of the app, a description of every feature and a single list of what gets
built next.

The most important rule is called the ladder: when a new kind of mistake shows up, it is fixed *and made impossible* in
the same change. First with types in the code, then with lint rules, then with architecture tests. A rule in prose is the
last resort. So the same mistake is never made twice, whichever session writes the code.

## What went fastest

From the first pull request to an app on Google Play went fast, and a lot happened in parallel.

- Around 690 pull requests, nearly all of them merged.
- About 160,000 lines of Kotlin, in 8 feature parts and 25 core modules.
- Hundreds of test files and a screenshot for every preview.

Novila isn't a full-time job. All of it was built now and then, on evenings and weekends, a while here and a while
there. The calendar says two months, but the time I actually put in is remarkably short. A lot happened while I was
doing other things: several sessions worked at once, and I came back to finished pull requests to read.

![The Today tab in Novila](screens/today.webp)

## What I take with me

The phone was never the limit. What decides it is how clearly you can say what you want, and how well you guard against
your own mistakes. The same goes for health, by the way: small steps, clear rules and kindness to yourself go a long
way.

Novila is free on [Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=en). Your data stays on your
phone.
