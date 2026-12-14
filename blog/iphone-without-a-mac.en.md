title: An iPhone app without a Mac
date: 2026-12-14
description: Novila is on Android. Now the iPhone app is in TestFlight, built from the same phone, without a Mac of my own. How it went, with Kotlin Multiplatform, SwiftUI and Revyl's Macs in the cloud.
---
Novila was built from my phone, and that phone is an Android. Even so, people asked early: is it coming to iPhone? The
answer is yes, and the first version is now in TestFlight. This is the story of building an iPhone app without owning a Mac.

## The problem

An iPhone app can only be built on a Mac. I don't have one, and I develop from my phone. The cloud sessions where
[Claude Code](https://claude.com/product/claude-code) writes the code run Linux, where Swift can't even be compiled.

So the question wasn't only *how* the app should look on iPhone, but how much of it could be built and tested without
a Mac at all.

## Three roads

The first road was the classic one: a fully native iPhone app in Swift, with everything built a second time. It gives
the most iPhone feel, but also two apps to build, test and keep in step, forever. For a project built on evenings and
weekends, it wasn't worth it.

Then I thought for a long time about two ways to share the code. One was Rust: write the core once and reach it from both
Kotlin and Swift through [UniFFI](https://mozilla.github.io/uniffi-rs/), which generates the bridge between the
languages. The other was Compose Multiplatform, where the Kotlin code Novila already has runs on both.

Rust would have given a neat, fast core, but the screens would still have had to be written twice, and every piece on
the iPhone side would have needed a Mac just to be tested. Testing is hard to get right when you don't own a computer
or an iPhone. That settled it.

The ground was also prepared. While Novila was still Android only, I built its modules with Kotlin Multiplatform in
mind, and chose AndroidX libraries that support it: Room for the day log, DataStore for the settings, and Jetpack's
ViewModel and lifecycle. When it was time for iPhone, the code mostly had to move, not be rewritten.

## The decision: share everything that can be shared

Novila is written in Kotlin. With Kotlin Multiplatform the same code runs on both Android and iPhone, and with Compose
Multiplatform the same screens do too. That became the foundation:

- **The logic is shared.** Everything that works out sleep, training, recovery and habits is the same code on both
  phones, tested the same way.
- **The screens are shared.** The cards, the charts and the scenes are drawn by the same code. Today, Training, Sleep,
  Nutrition, breathing, the intro and the settings are all shared.
- **The frame is real iPhone.** The tab bar, navigation, text fields and haptics are SwiftUI, so the app feels like an
  iPhone app and gets iOS's glass where it belongs.
- **What only exists on iPhone is Swift.** The widget, Live Activities, Apple Health, Siri and Shortcuts.

Rewriting every screen in SwiftUI stayed as the fallback. But the interface is around 54,000 lines, and anything that
only exists in Swift can only be proven on a Mac. The
price of sharing is a slightly larger app, and I took it.

## The test that decided it

Before anything was built for real, we ran a trial: the Sleep tab, shared, inside a SwiftUI frame. If it didn't feel
right, the whole plan would be swapped for SwiftUI everywhere.

The trial ran on 5 December on an iPhone simulator on [Revyl](https://revyl.com)'s Macs in the cloud. I watched the
recording on my phone and decided: this holds. Two days later the whole app started for the first time, with the intro
in Swedish, four tabs and navigation back and forth.

![Novila's intro on iPhone, recorded on Revyl](images/iphone-intro.webp)

## How it's built without a Mac

The missing piece came from [Hive](https://hive.codes). That's where I got the tip about Revyl, and Revyl is
integrated into Hive. It worked straight away: now I can build the iPhone app and run it both in a simulator and on a
real iPhone in the cloud, from my phone.

The work is split between two kinds of machines:

- **Linux in the cloud** writes the code, runs the tests for the shared logic and checks that the Kotlin code for
  iPhone compiles. That's where nearly everything happens.
- **Revyl's Macs** build the iPhone app and run it in a simulator or on a real iPhone. I watch and drive it in my phone's browser. They're
  used only when something on iPhone needs proving, not for every change.

The more that is shared, the more can be proven on Linux, and the less often a Mac is needed.

## What pushed back

Some things worked the first time. Others didn't.

- **The widget got too little memory.** An iPhone widget gets around 30 MB, too little for the shared code with its
  screens. The fix: the app writes an encrypted summary that the widget only reads. It never touches the database.
- **The intro never finished.** An unsigned simulator build wasn't allowed to use the keychain, so nothing was saved.
  Signing the build fixed it.
- **A figure turned completely black.** A blend mode that worked on Android multiplied the colours to black on iPhone.
  Now a test guards against it happening again.
- **Apple Health doesn't say no.** If you turn off a type of data, the app only sees that there is nothing, never that
  you said no. The app had to learn that silence doesn't mean something is wrong.
- **Not everything exists on iPhone.** There's no way for an app to read the Clock app's alarms or turn on a Focus, so
  those features from Android simply aren't there, and the app says so.

Each of those mistakes was fixed and made impossible in the same change, just as on Android.

## iPhone for real

Most of what makes an app feel at home on iPhone is now in place: reminders, reading from Apple Health, a widget and
Control Center controls, Siri and Shortcuts, the calendar, and Live Activities for strength sessions, breathing and
recipes, so your session shows on the lock screen and in the Dynamic Island.

And the same promise as on Android: your data stays on your phone. The app collects nothing, sends nothing and has no
AI.

![The Today tab in Novila on iPhone, with the SwiftUI tab bar, recorded on Revyl](images/iphone-today.webp)

## Where it stands

The Apple account, the app's place in App Store Connect, the texts and the privacy details are done. And the first real
build is finished in TestFlight, signed and uploaded from a Mac in the cloud, without me touching a Mac. Now the first
testers get to try it
on their own iPhones and say how the haptics, VoiceOver and the bounce when you scroll feel in the hand.

I'll write here when it's ready to try. Until then, Novila is on
[Google Play](https://play.google.com/store/apps/details?id=se.novila).
