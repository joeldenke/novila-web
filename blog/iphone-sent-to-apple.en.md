title: Novila for iPhone has been sent to Apple
date: 2026-12-25
description: Novila for iPhone is with Apple for review. What the app does, how Compose Multiplatform lets two phones share one app, and how you test on iPhone without a Mac.
---
"iPhone friends, I haven't forgotten you." That's what I wrote when Novila was shown on Product Hunt in early December.
On Christmas Day I sent the iPhone app to Apple.

You can't download it yet. First Apple reviews it, and then I release it on the App Store. But the app is built, tried
on real iPhones and sent in. Here's what it is.

## An app for the curious

Many apps can measure how you slept. Fewer help with the next question: what do I do with that?

Novila is for you if you're curious about what works for you. Not for chasing numbers, but for understanding how sleep,
training and food fit together in your own life. You log a little, or let Apple Health do it, and Novila tells you in
plain words what seems to go together.

![The Today tab in Novila on iPhone](store-today-en.webp)

And it's kind about it. No grade for your night, no red numbers and no days in a row to lose. A day without a log is
just unknown, not failed. Rest days count too.

## Test it on yourself

Say you wonder whether the screen in bed changes how you sleep. You can read what's true for people in general, but that
doesn't tell you how it is for you. In Novila you can find out:

- **You pick a question.** Late coffee, a screen in bed or a walk in the morning, for example.
- **Novila shuffles the days.** Fourteen days, some with and some without. The shuffle means it isn't only the calm
  evenings that go without a screen.
- **You live as usual.** If a day doesn't suit you, swap it with another in the same week. If it didn't go as planned,
  that day simply doesn't count.
- **Your own nights answer.** Novila compares how long you slept and how rested you felt, and says how sure the answer
  is.

Sometimes the answer is that it makes no difference worth caring about. Sometimes there aren't enough nights, and then
Novila says so instead of guessing. Both are good answers. You get to stop struggling with something that doesn't matter
for you.

And if something works, you can keep it as a habit.

![The discoveries screen in Novila on iPhone, with made-up example data](store-discoveries-en.webp)

All of this is done with fixed rules, not AI. That's why Novila can always explain why it says what it says.

## The rest of the day

Around the experiments is what you need day to day:

- **Training.** A weekly plan that follows your days, your time and the equipment you have. A drawn figure shows every
  exercise and the muscles at work. When you're low on energy, the session gets lighter.
- **Sleep.** Log the night yourself or read it from Apple Health, and see how regular your sleep is.
- **Food.** A food diary in plain words, without calories, and more than 40 recipes to suit how you eat and what you
  can't have.
- **Breathing.** Short, calm exercises for the evening.

![A strength session in Novila on iPhone](store-workout-en.webp)

## At home on iPhone

An app that comes from Android shouldn't feel like a guest on iPhone. So the frame is built with Apple's own tools, and
what's special about iPhone gets to be special:

- **Apple Health.** Novila can read steps, active energy, workouts and sleep, only what you say yes to. It writes
  nothing back. If you have an Apple Watch, your nights and workouts can come in that way.
- **The Lock Screen and Dynamic Island.** A strength session, a breathing exercise or the steps of a recipe show there
  while you're at it, so you don't have to go looking for the app with dough on your hands.
- **The widget.** The next step in your day on the Home Screen, and a glass of water with one tap.
- **Siri, Shortcuts and Control Center.** Log a glass of water or a habit without opening the app.

### What didn't come along

An app on iPhone can't read the Clock app's alarms or turn on a Focus. Those parts are only on Android, and the app
doesn't pretend otherwise. There's no app for Apple Watch yet either.

## One app, two phones

Now for the fun part, if you wonder how something like this is built.

Usually you write an app twice: once in Kotlin for Android and once in Swift for iPhone. Two apps to build, test and keep
alike. Novila is mostly one single app instead, with two different frames.

![How Novila is built: a shared part in the middle, with an Android frame and an iPhone frame](how-shared-en.webp)

- **Kotlin Multiplatform shares the thinking.** Everything that counts and decides, like the experiments' shuffle, the
  training plan and your sleep, is the same code on both phones. The same days give the same answer.
- **Compose Multiplatform shares what you see.** Compose is Android's way of building screens: you describe what the
  screen should look like, and Compose draws it. With Compose Multiplatform the same description can be drawn on iPhone.
  So the cards, the charts and the figure showing the exercises aren't copies. They're the same.
- **SwiftUI is the frame.** The tab bar, the swipe back and the haptics are Apple's own. Compose draws everything itself,
  so it can't make Apple's real glass. So Apple gets to do what Apple does best.

In numbers, a little over 70,000 lines of code are shared by both phones. A little over 9,000 are only for iPhone, and
just under 2,000 of those are Swift. Blank lines, comments and tests aren't counted.

There's a price. The app gets a few megabytes bigger, and two ways of building screens meet at every edge. But when I fix
something in the sleep log, it's fixed on both phones at once. That's worth a lot when you're on your own.

## The roads I didn't take

Compose Multiplatform wasn't the only way. Two others were on the table for a long time.

### Everything in SwiftUI

It's Apple's own way, and the one that feels most like iPhone. Everything new from Apple works from day one, and the app
gets smaller.

But every screen would have had to be written once more, and then kept alike forever. The screens alone are almost
50,000 lines. And I can only build and try the Swift code of an iPhone app on a Mac. Every little change would have had
to wait for a Mac in the cloud, instead of being tested right where the code is written.

So SwiftUI became the frame, not the whole house. And it was the backup plan if the trial with Sleep hadn't held up.

### Rust with UniFFI

Rust is a fast and strict language that works on both phones. [UniFFI](https://mozilla.github.io/uniffi-rs/), from
Mozilla, builds the bridge so that both Kotlin and Swift can call the same Rust code. The idea was one common core in
Rust, with an app of its own around it on each phone. It was tempting for a long time.

Three things settled it:

- **The screens aren't shared.** UniFFI shares what counts, not what you see. All the screens would still have had to be
  written twice, and that's where most of the work is.
- **The logic was already there, in Kotlin.** It was written and tested. Moving it to Rust would have meant rewriting
  something that worked.
- **A bridge to look after.** Three languages instead of two, and a border between them where bugs can hide. The iPhone
  side would still have needed a Mac to be tested.

Rust is fast, but Novila works on your days, not on millions of things a second. Speed was never the problem.

### That's why Compose Multiplatform

The code was already in Kotlin and the screens already in Compose, so most of it could be moved instead of rewritten. It
was also the only one of the three that shares both what thinks and what you see. For a big team with an iPhone group,
the answer might have been another. For one person with a phone, it was right.

## Why Revyl?

iPhone apps can only be built on a Mac, and I don't have one. I develop from my Android phone, and the code is written in
the cloud on computers running Linux. They can build almost everything in Novila, but not the iPhone app itself.

[Revyl](https://revyl.com) fills that gap. It has Macs in the cloud that build the app, and an iPhone simulator that
starts it. I get a link, open it in my phone's browser and see the app running. I can tap, swipe and look around, on an
iPhone that doesn't exist, from a phone that's an Android.

You can also ask for things in plain words, like "open Sleep and log a night", and get a picture back of what happened.
The screenshots of the app for the App Store were taken there.

It's also where the whole idea was decided. Before I moved all the screens we tried a single one, Sleep, in an iPhone
frame. If it hadn't felt right, it would have been SwiftUI everywhere.

## How it's tested

I don't use Revyl for every little change. It takes time and costs money. The rule is instead that as little as possible
should need a Mac to be proven:

- **First the logic.** Novila has around 3,500 tests, and most need no phone at all. They check, for example, that an
  experiment with too few nights says exactly that.
- **Then the looks.** Almost 600 saved pictures show what the screens should look like. If something changes, the
  difference shows right away. Because the screens are shared, the pictures help iPhone too.
- **Then that nothing is forgotten.** One test goes through every screen on Android and speaks up if it's missing on
  iPhone.
- **Last, what only an iPhone can answer.** The widget, the Dynamic Island and the swipes are tried on Revyl, and how it
  feels in the hand on a real phone.

A favourite bug: the figure showing the exercises turned completely black on iPhone. On Android it looked just right. The
two phones mixed colors in different ways, and on iPhone everything was multiplied by black. Once we'd found it, we wrote
a test that draws the figure the way iPhone does. Now we'd notice without an iPhone, if it ever happened again.

The whole journey there is in [An iPhone app without a Mac](https://novila.app/blog/iphone-without-a-mac/).

## Your data stays with you

The promise is the same as on Android. No account, no ads and no analytics. What you log is stored encrypted on your
iPhone, and Novila has no code that connects to the internet. What Novila reads from Apple Health never ends up in
iCloud.

You can save a copy of your own whenever you like, and delete everything whenever you like. The copy also works between
Android and iPhone, so if you change phones you can bring your days with you.

## What happens next

Apple goes through the app. They may have questions or want me to change something, so I won't promise a date.

I'll write here the day you can download it. If you have a question, or want to tell me what you'd like to test on
yourself, write to novila@joeldenke.se.

If you have an Android phone, you don't have to wait. Novila is already on
[Google Play](https://play.google.com/store/apps/details?id=se.novila).
