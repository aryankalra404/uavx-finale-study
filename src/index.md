# C-DAWN finale study book

<p class="lead">This book prepares the presenter for the PUSHPAK Grand Challenge 2026, GC-1 "UAV-X: Resilient BVLOS Swarm" grand finale at IIT Bombay on <strong>17 December 2026</strong>: a 20-minute talk that is stopped at 20 minutes, then 10 minutes of questions from the jury. It covers every slide of the deck, every number on it, the system behind it, the prior art, the hard questions and the honest limits.</p>

::: note The rules this book follows
- **Every number names its simulator**: *uavsim* (the organisers' simulator: ArduPilot SITL and Gazebo) or *twin* (our own fast simulator running the same code). All finale results are uavsim flights of the submitted code, tag `stage2-submission`, commit `c68721a`.
- **Every number comes from a logged run**, and the chapter [Every number explained](numbers.html) says which flight and which file.
- **Nothing here is new evidence.** The book explains the deck; where the deck and its sources disagree, the book says so.
:::

## How to use it {#use}

| If you have | Read |
|---|---|
| Ten minutes before the pitch | The [last look](lastlook.html) |
| Three days (start here) | The [study plan](plan.html): what to learn in what order, what to skip, a check at the end of each day |
| 10 minutes | [Numbers cheat-sheet](cheatsheet.html), then the "one point to land" box of each slide in [The pitch](pitch.html) |
| 1 hour | [The pitch, slide by slide](pitch.html) aloud with a timer, then the [Q&A bank](qa.html) with the answers closed |
| An evening | [System deep dive](system.html), [Hardware](hardware.html) and [Background](background.html), so you can answer the follow-up to any answer |
| A second evening | [Literature review](prior-art.html) and [Regulation](regulation.html) |
| The night before | [Q&A bank](qa.html#fair) fairness questions and [Limitations](limits.html) |

**Navigation.** The left column lists the chapters and, for the open chapter, its sections. The right column lists the headings of the page you are on and follows your scrolling. Press <kbd>/</kbd> to search the whole book (try `82.2`, `ETX`, `CBBA` or `geofence`), <kbd>[</kbd> and <kbd>]</kbd> for the previous and next chapter, <kbd>t</kbd> for the top of the page. Every heading has a link: hover over it and click the `#`.

## The chapters {#chapters}

<div class="grid2">
<div class="card"><h3>Start here</h3><p><a href="plan.html">Study plan, 14–17 Dec</a>: what to learn, in what order, and what to leave out, with a check at the end of each day.</p><p><a href="lastlook.html">Last look before the pitch</a>: the ten minutes before you walk in. The story, the key numbers, the slide 4 papers in one line each, the drone and hardware words, and the hardest questions.</p><p><a href="basics.html">0. Drones from zero</a>: how a quadcopter flies, what ArduPilot does and what our code does, GUIDED mode and why RTL is refused. Thirty minutes, with diagrams.</p></div>
<div class="card"><h3>The talk</h3><p><a href="pitch.html">1. The pitch, slide by slide</a>: the slide, the words, the timing, the cue, the one point to land and the likely questions, for all 19 main slides and 4 backups.</p><p><a href="numbers.html">2. Every number explained</a>: what each figure means, how it was measured, which flight and file it comes from.</p><p><a href="cheatsheet.html">3. Numbers cheat-sheet</a>: every figure on one printable page.</p></div>
<div class="card"><h3>The system</h3><p><a href="system.html">4. System deep dive</a>: the line designer, the clock-slot conveyor and its period, the radio model, routing, store-and-forward, loss detection, bridges, the safety filter, the geofence and emergencies. Read from the code.</p><p><a href="hardware.html">5. From simulation to hardware</a>: Pixhawk and ArduPilot, Raspberry Pi against Jetson, cameras and plates, mesh radios, batteries, time sync, and the test ladder.</p></div>
<div class="card"><h3>Background</h3><p><a href="background.html">6. Background a judge assumes</a>: MAVLink, flight modes, ROS 2, SITL, ArUco, radio basics, ETX, delay-tolerant networking, graphs, coverage and collision avoidance.</p><p><a href="prior-art.html">7. Literature review in depth</a>: every paper on slide 4 and related work, verified, with "how is this different from X?" answers.</p><p><a href="regulation.html">8. Regulation and safety in India</a>: Drone Rules 2021, Digital Sky, the airspace map and BVLOS, from official sources.</p></div>
<div class="card"><h3>Defending it</h3><p><a href="qa.html">9. Professors' Q&amp;A bank</a>: short spoken answers with evidence, hostile questions included.</p><p><a href="limits.html">10. Limitations and future work</a> and <a href="glossary.html">11. Glossary</a>.</p><p><a href="course.html">Archive: the original 7-day course</a>, with 78 flashcards and animated diagrams, kept unchanged.</p></div>
</div>

## C-DAWN in 60 seconds {#sixty}

::: say
Searching a forest beyond radio range means finding sites and getting each report home within seconds, while batteries run down and links and drones fail. C-DAWN solves it with one structure: a straight line of drones, anchored at a gate relay beside the ground station, that turns about it and sweeps the forest like a clock hand. Its drones sit 0.95 of the radio range apart, so every drone that searches is also a relay. The line is longer-lived than any battery, so it runs as a conveyor on a shared GPS clock: at each step a fresh drone enters at the gate, every drone moves one slot out, and the drone at the tip, the one longest in the air, flies home to charge. No message is needed to keep it turning. Spares search the rest of the forest, bridge holes left by lost drones and answer emergency regions. In the organisers' simulator, on the submitted code, it found 9 of 10 sites in the Stage 2 scenario, every one at the GCS within 10 seconds, and in six flights it never crossed R_SAFE, the geofence or the battery limit.
:::

## The finale at a glance {#finale}

| Item | Detail | Source |
|---|---|---|
| Date and place | 17 December 2026, IIT Bombay, in person | finale e-mail of 6 Dec 2026 |
| Format | 20 min talk, stopped at 20 min; then 10 min Q&A | organisers' presentation guidelines, 8 Dec 2026 |
| Bring | a laptop with the submitted code; the jury may ask for code, logs or a re-run. "Results that cannot be reproduced will not be scored." | same guidelines |
| Videos | real simulation output only, unedited, sim clock visible, playback speed on the slide | same guidelines |
| Weights | mission completion 25 %, communication resilience 25 %, relay and role management 20 %, fault recovery 15 %, safety 10 %, innovation 5 % | same guidelines; problem statement |
| Slides required | problem and method with assumptions; literature review; results (a)–(f) with videos and key metrics; one slide on hardware readiness | same guidelines |

The guidelines ask each result to report "mission completion time, packet loss (if any), communication downtime, minimum inter-UAV separation, and geofence violations". That is why every result slide carries the same five-row "key metrics" panel.

## Before the day {#before}

From the deck's own checklist (`pitch_script.md`) and this book's checks:

1. Rehearse twice against a timer. The spoken text is about 12.5 minutes at 140 words a minute; with videos and slide changes it lands near 17–19 minutes. If over 19:30, cut words, not slides.
2. Play every video once in PowerPoint on the presenting laptop. Check each cue on the disturbed clips against the on-screen sim clock.
3. The deck may be rebuilt if the R_SAFE 15 m flight (`fin_b_rs15_s1734`) lands. If it does, re-read the safety slide and the R_SAFE question in [the Q&A bank](qa.html#q-rsafe15). The slide images in this book were taken from the deck of 13 December 2026, 22:21.
4. Have the backup slide "Reproduce" (slide 20) ready: it names every archive and the commands to re-check them.
5. Know the two answers you must never fumble: [how loss is detected](qa.html#q-detect) and [why the second layout](qa.html#q-layout).

::: warn Small differences between the deck and its notes
The deck has **19 main slides and 4 backups** (23 in all); the request for this book said 18 and 5, but the cover is a main slide and there are four backups. `pitch_script.md` lists a backup "architecture" that is not in the deck (the deck has "whole-mission videos" instead), and says "Backup slide 19 has the commands"; the commands are on slide 20. The book follows the deck.
:::
