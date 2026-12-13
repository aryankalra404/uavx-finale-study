# Study plan, 14 to 17 December

<p class="lead">What to learn, in what order, and what to leave out. Three days are enough if you follow the order: first understand the system, then own the talk, then defend it. Each day ends with a check: if you cannot pass it, repeat that day's core before moving on.</p>

## What matters and what does not {#priority}

The finale is a 20-minute talk and 10 minutes of jury questions. Everything below is weighed by that. **Must** means learn it until you can say it without the page. **Should** means read it once and be able to find it. **Skim** means know it exists and the one or two lines given here.

| Chapter | Priority | Learn | Leave out |
|---|---|---|---|
| [0. Drones from zero](basics.html) | <span class="prio">Must</span> | How it flies; ArduPilot versus our code; GUIDED and RTL | Part-by-part sim settings |
| [1. The pitch](pitch.html) | <span class="prio">Must</span> | The words, the timing, the one point to land on each slide | Nothing: this is the talk |
| [3. Numbers cheat-sheet](cheatsheet.html) | <span class="prio">Must</span> | Every number on it, with its simulator | Nothing |
| [9. Q&amp;A bank](qa.html) | <span class="prio">Must</span> | Every answer, out loud, with the answer closed | Nothing |
| [10. Limitations](limits.html) | <span class="prio">Must</span> | Each weakness and its honest answer | Nothing |
| [4. System deep dive](system.html) | <span class="prio">Must</span> for designer, rotation, period, radio, loss, bridges, safety | The idea and the mechanism of each | File paths and line-level detail: know they exist |
| [2. Every number explained](numbers.html) | <span class="prio should">Should</span> | How the five key metrics are defined; where the slide 9–16 numbers come from | Which log line each number is in |
| [5. Simulation to hardware](hardware.html) | <span class="prio should">Should</span> | The stack on one drone, Pi or Jetson and why, mesh radio choice, the test ladder | Exact prices and weights |
| [6. Background](background.html) | <span class="prio should">Should</span> | MAVLink, flight modes, SITL, ETX, delay-tolerant networking | Graph theory and coverage maths beyond one sentence |
| [7. Literature review](prior-art.html) | <span class="prio should">Should</span> | What is new in one paragraph; the slide 4 papers by name and idea; "how is this different from X?" | Volumes, pages and DOIs |
| [8. Regulation](regulation.html) | <span class="prio skim">Skim</span> | Drone Rules 2021 and Digital Sky; green zone up to 400 ft (120 m); BVLOS is not routine and needs permission | Fees, forms, penalties |
| [11. Glossary](glossary.html) | <span class="prio skim">Skim</span> | Look up words as you meet them | Reading it end to end |

**What you can safely ignore:** deriving the radio formulas (know what they do, not the algebra), citation details, regulation fees and forms, exact hardware prices, and individual log file names. No judge wins or loses a point on them.

## Day 1: Monday 14 December, evening (about 3 hours) {#day1}

1. [Drones from zero](basics.html), 30 min.
2. Watch the [conveyor animation](course.html#conveyor) for five minutes. This is the whole idea; everything else is detail.
3. [System deep dive](system.html): architecture, line designer, clock-slot rotation, hand-over period. 1 hour.
4. [The pitch](pitch.html), read silently with the slides, all 19 main slides. 1 hour.
5. [Cheat-sheet](cheatsheet.html), first read. 20 min.

::: take Check before you sleep
Explain, without notes and in under a minute: why a line, why 0.95 of the radio range apart, how the conveyor keeps the line flying longer than a battery, and what ArduPilot does versus our code.
:::

## Day 2: Tuesday 15 December (about 6 hours) {#day2}

1. [System deep dive](system.html): radio model, ETX, store-and-forward, loss detection, bridges, safety filter, layers, geofence, emergencies, live parameter changes. 2 hours. Watch the [mesh animation](course.html#mesh) and the [switch-off animation](course.html#switch-off) on the way.
2. [Every number explained](numbers.html): the five metric definitions, then slides 9 to 16. 1 hour.
3. The pitch **aloud with a timer**, twice. Note where you run over. 1 hour.
4. [Q&amp;A bank](qa.html), first pass: read each question, answer aloud, then open the answer. Mark the ones you missed. 2 hours.

::: take Check
The full talk lands between 19 and 20 minutes. You can answer, in 30 seconds each: "Is this hardcoded?", "What happens when the GCS link drops?", "How do you detect a lost drone?", "Why only 8 of 10 at R_COMM 50?", "How do the twin and uavsim compare?"
:::

## Day 3: Wednesday 16 December (about 6 hours) {#day3}

1. [Hardware](hardware.html) and [Background](background.html), the Should parts. 2 hours.
2. [Literature review](prior-art.html): "What is new", the slide 4 papers, "how is this different from X?". 1 hour.
3. [Regulation](regulation.html), skim. 20 min.
4. [Limitations](limits.html), every section. 30 min.
5. The [78 flashcards](course.html#cards) once through. 1 hour.
6. A **full mock**: someone else times the talk and asks ten questions from the Q&amp;A bank in random order. 1 hour.

::: take Check
The marked Q&amp;A questions from Day 2 all answered cleanly. The mock talk on time. No answer longer than 40 seconds.
:::

## Thursday 17 December, morning {#day4}

No new material. Read the [last look](lastlook.html) and the cheat-sheet once, say the pitch aloud once, and read [Limitations](limits.html) and the [fairness questions](qa.html#fair). Sleep matters more than one more chapter.

## How to answer a question {#answer}

1. **Answer first**, in one sentence. Yes, no, or the mechanism.
2. **One piece of evidence**: a number with its simulator ("in uavsim, on the submitted code, …") or the file that does it.
3. **One limit**, only if it is relevant ("we have not tested that at R_SAFE 15 in uavsim").
4. **Stop.** 20 to 40 seconds. Let them ask the follow-up; that is where you score.

If you do not know: say so, say what you did test, and say how you would test the rest. See [If you don't know](qa.html#unknown).

## How to speak {#speak}

- Use the plain words of the "Say" boxes in [the pitch](pitch.html), not the technical register of the system chapter. Say the technical term, then what it means: "ETX routing, which means each link is weighed by how many tries a packet needs."
- Always name the simulator beside a number: "in uavsim" or "in our twin". Never "the simulator" alone.
- Never claim more than the evidence shows. An honest limit said first earns more trust than a strong claim the jury can break.

## Explain C-DAWN three ways {#three}

::: say In 10 seconds
A line of drones turns about a relay beside the ground station, like a clock hand: every drone searches and relays at once, and a battery conveyor on a shared GPS clock keeps the line flying for the whole mission.
:::

**In 60 seconds:** the version on the [start page](index.html#sixty).

**In 2 minutes:** the 60-second version, then add one of these, chosen by who is asking: for a controls person, the safety filter (6 s look-ahead, separation planned before it is needed); for a networking person, ETX routing and store-and-forward; for a hardware person, the stack on one drone and why the shared clock needs only GPS time.
