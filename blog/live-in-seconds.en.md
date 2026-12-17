title: From idea to my phone in seconds
date: 2026-12-17
description: For the first time, a change made in the cloud showed up right away in the app on my phone, without reinstalling or restarting. About Niodyne, and why building something real doesn't need a desk.
---
Today something happened that I've been waiting for. I asked for a change in Novila, and a few seconds later it was
there, in the app already open on my phone. No new install, no restart. The screen stayed right where I was.

## What happened

I build Novila only from my phone. No computer, no Android Studio. I write the code together with
[Claude Code](https://claude.com/product/claude-code) in a cloud session, and I test on the same phone I write from.

Until now, every change meant the same thing: wait for a new test build, install it, open the app again and find my
way back to the right screen. It works, but there's a long way between a thought and a feeling.

Today we changed the headline on the welcome screen. Building the change took about six seconds. Sending it to the
phone and putting it into the running app took about eighteen. Then the new headline was there, on my Pixel, in the
middle of the app that was already running.

It's a small change. But it felt big.

## How it works

The tool is called Niodyne. It's our own, small and made for just this.

- **Only what changed.** Instead of a whole app, the build makes only the parts of the code that actually changed.
- **Straight into the running app.** Those parts are sent to the phone and swapped into the running app through
  Android's own debugging connection, wireless debugging.
- **A private network.** The cloud reaches the phone through my own private Tailscale network, not through anything
  open on the internet.
- **A tiny helper for pairing.** Android only allows pairing while its pairing dialog is on screen. So a tiny helper app
  on the phone handles the first pairing right from the notification shade. It's done once.

## What it doesn't touch

This exists only in test builds. The version you download from Google Play never has it. And it has nothing to do
with your health data: Novila keeps it on your phone, and the app makes no network calls.

## Honest about the limits

This is new, and there are things it can't do yet.

- If I change texts or other resources, or add new methods to the code, a quick reinstall is still needed.
- We're still refining it. Right now we're working on screens that haven't been opened yet, so a change shows up
  there too.

That's fine. Most of what I change in an evening is small tweaks, and those now show up in seconds.

## Why it matters

When the distance between an idea and holding it in your hand shrinks to seconds, the way you build changes. You try
more. You see right away whether something feels right, instead of guessing and waiting. It's the same thing that
holds for health: short, kind feedback makes it easier to keep going.

And all of this happens even though the only computer I have is the phone in my pocket. You don't need a desk to build
something real. You need an idea, a little patience and tools that meet you where you are.

![The Today tab in Novila](screens/today.webp)

Novila is free on [Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=en). Your data stays on your phone.
