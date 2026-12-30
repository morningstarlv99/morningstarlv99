<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <img alt="Morningstar: coder and gamer who likes to vibe. A pixel-art desk with a plant, a monitor full of code, a steaming mug and a sleeping cat." src="./assets/banner-light.svg" width="100%">
</picture>

> You fail only if you stop doing.

Coder and gamer who likes to vibe. Here are two things I made: a cat that lives on your taskbar, and a generator that turns a lesson into a game. Both are free and open source.

## [Cursor Cat](https://github.com/morningstarlv99/cursor-cat)

<a href="https://github.com/morningstarlv99/cursor-cat"><img alt="A small grey and white cartoon cat wakes up on a taskbar, runs after the mouse pointer, waves, meows with a heart, then falls asleep again." src="./assets/cursor-cat.gif" width="100%"></a>

A tiny cat for the Windows taskbar. It runs after your pointer, waves when you stop near it, and dozes off when you do. **[Download it for Windows](https://github.com/morningstarlv99/cursor-cat/releases/latest)**

- **Drawn from math.** Every frame is computed on a canvas, with no sprite images, so it stays sharp at any size and smooth at any refresh rate.
- **Stays out of the way.** It never takes focus from the app you're using, and it asks Windows when something goes full screen so it can hide.
- **Keeps to itself.** It makes no network connections, and a test checks that.
- **Tested where it runs.** Every push is tested on a real Windows machine, which then builds a single `.exe` that needs no installer.

`JavaScript` `Electron` `Canvas` `Windows API` `GitHub Actions`

## [LGS: Learning Game Generator](https://github.com/morningstarlv99/LGS)

<a href="https://github.com/morningstarlv99/LGS"><img alt="A learning game: sliders change a sine wave until it matches a dashed target, both goals turn green, and a question about it is answered correctly." src="./assets/lgs.gif" width="100%"></a>

Describe a lesson in one JSON file and get back a game with live simulations: explore, predict, apply, then use the idea somewhere unfamiliar. **[Play one in your browser](https://morningstarlv99.github.io/LGS/)**

- **One file out.** Each game is a single HTML page with no libraries and no server, and it works offline.
- **Checks its own teaching.** The build stops if a worked answer doesn't match what the simulation computes.
- **Played by its tests.** They go through every level in a real browser three times: all right, all wrong, and with the keyboard alone. Every page gets an accessibility scan.
- **Six kinds of simulation,** including circuits, logic gates, probability and matrices.

`JavaScript` `Node.js` `Canvas` `HTML and CSS` `Accessibility`

## How I work

I decide what a project should do and when it's good enough. I write the code with Claude, an AI coding assistant, and rely on automated tests to catch what we both miss. The commit history shows it.

<sub>The banner is pixel art drawn by [a short Python script](scripts/banner.py). The cat clip is the app's own drawing code on a mock desktop.</sub>
