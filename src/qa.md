# 9. Professors' Q&A bank

<p class="lead">The questions most likely in the 10-minute viva, hostile ones included. Each answer is written to be <b>spoken in 20–40 seconds</b>; the evidence line underneath is what to point at if they push. Click a question to open it (or use "Open all"). Every number names its simulator.</p>

::: note In plain words
Answer first in one sentence, give one number with its simulator, add a limit only if it matters, and stop. Practise with the answers closed: read the question, say your answer aloud, then open it and compare.
:::

::: note How to answer
1. **Answer first, in one sentence.** Then the number. Then stop.
2. **Concede what is true.** "Yes, that is a limitation; here is how often, and why." Judges reward honesty more than spin.
3. **Never guess.** "I don't have that number here; it is in the flight's log and I can show it" is a good answer.
4. **Point at slide 19** (left up during Q&A) when a question touches a criterion.
:::

<a class="watch" href="course.html#cards"><b>Practise</b> The 78 flashcards from the original course: question first, tap for the answer (opens the original course).</a>

## Fairness and honesty {#fair}

::: qa Is any of this hard-coded to the scenario? {#q-hardcode}
No. Every world value (forest size, GCS position, pads, R_COMM, R_SAFE, T_MAX, fleet) is read at run time from the organisers' manifest and `params.yaml`, and a test fails the build if a world value is typed into the code. The proof is flight (b): we changed the .yaml, ran the same code, and the designer re-sized the line by itself (9 slots at T_MAX 15, 14 at R_COMM 50).

*Evidence:* the no-hardcoding audit in the test suite; [Backup slide 21](pitch.html#s21).
:::

::: qa Do the drones read the simulator's ground truth? Is that cheating? {#q-fair}
No. A drone knows only its own camera, its own telemetry, the radio and the manifest. A test audit fails if any autonomy, comms or backend code imports the twin's ground truth or reads the organisers' ground-truth files, world, scene or pose topics. Ground truth is read only afterwards, by the scoring scripts, to check our reports.

*Evidence:* the fair-play audit (S17 in our source-of-truth list); 817 tests passed at hand-in.
:::

::: qa You wrote the radio model yourselves. Couldn't it be too kind? {#q-radio}
It is deliberately strict: no link at all beyond R_COMM, standard log-distance path loss, BPSK bit errors, and the evaluators' bit-error and packet-loss settings on top. There is no side channel: every packet between our processes goes through it. It is an assumption, stated on slide 3, with every value in one scenario file. If you want it harsher, the 20 % loss in flight (c)–(e) is that test: 29 of 29 reports still arrived (uavsim).

*Evidence:* [System: radio model](system.html#radio).
:::

::: qa Which code version did you fly? Is it what you submitted? {#q-version}
All finale flights ran `c68721a`, tag `stage2-submission`. It differs from the commit named in our Stage 2 report, `9a820cc`, only in documents and three demo-video scripts that are never flown: no change under `cdawn/`, `scenarios/`, `scripts/` or the requirements.

*Evidence:* `git diff --stat 9a820cc c68721a`.
:::

::: qa Why did you use a second site layout? Did you pick an easy one? {#q-layout}
Every flight with the judged settings on the hand-in layout misses marker 2, because it appears right behind the sweep. To show the design isn't tuned to one layout, we drew five fresh seeds and committed them before looking at any, flew each in the twin, and picked one. To be fully honest: we chose the selection measure after those twin runs. All five seeds' results are published. And on that second layout we also had our one false report, which we show.

*Evidence:* `eval_results/finale_seed_pick_20261210/README.md`; commit `235a100d`.
:::

::: qa Are the videos edited? {#q-video}
No cuts. We keep every Nth frame at one constant rate, so a video is the simulation sped up evenly; the sim clock is on screen and the speed under each video (for example ×37.7 for flight (a): every 34th frame). The organisers' guidelines ask for exactly that.
:::

## The results {#results}

::: qa Why only 9 of 10 in the Stage 2 scenario? {#q-nine}
Marker 2 appeared at 29.5 minutes in the south-west corner, just after the line had swept that corner, and no camera saw it before the end. It is a coverage-timing miss, not a lost report: nothing was dropped on the radio. The T_MAX 15 and R_COMM 50 flights on the same layout, whose lines run on different timing, both found it. The mitigation is spares that also search behind the line; it is not in the submitted code.

*Evidence:* uavsim `fin_a_b100`; [Limitations](limits.html#behind).
:::

::: qa Why did T_MAX 15 find 10 of 10 when the judged setting found 9? {#q-tmax15}
Timing on this layout, not a better design. The shorter line sweeps on different timing and reached marker 2 at 2079.0 s (uavsim). I wouldn't claim a shorter battery is better: it covers 51 % of the forest under the line against 69 %.
:::

::: qa Why only 8 of 10 at R_COMM 50? {#q-rcomm50}
Coverage. Half the range means 47.5 m hops; the 14-slot line covers half the forest. Markers 6 and 7 were never under a camera: from the organisers' pose log, the closest pass at search height was 72.5 m and 31.6 m, and the camera reaches 31.1 m either side (uavsim). Nothing was lost on the radio, the line had zero downtime, and every safety limit held. In the twin the same case found 10 of 10, so the misses depend on paths, not on a failure.
:::

::: qa You report "detected in 0.2 seconds". How is that possible? {#q-detect}
I should be precise. In these flights the drones were switched off through our evaluators' panel, so our GCS, which issued the command, declared the loss at once; 0.2 s is the drone's silence when it was declared. An unannounced failure, a dead radio or a crash, is detected from silence: at least the 5 s heartbeat timeout, longer when links are lossy, and only where a route to the drone should exist so an out-of-range searcher never raises a false alarm. The recovery after detection is the same in both cases: turns handed to a spare, bridge ordered.

*Evidence:* `gcs.py` `switch_off` and `_chain_says_lost`; [System: loss detection](system.html#loss).
:::

::: qa 82 seconds to recover from losing the gate is slow. {#q-82}
It is the time for a spare to take off from the apron under the one-move-at-a-time rule and fly to the gate slot one separation above the line: ordered 11.9 s after the loss, launched about 35 s after it, every line drone routed at 82.2 s (uavsim). During it no report was lost: finds wait on board. Launching the bridge and the replacement together would cut it, as would holding one spare airborne near the gate; neither is in the submitted code.
:::

::: qa The emergency response took 298 seconds. Why? {#q-emergency}
We send a spare only when its checked route (separation, battery, landing place, geofence) arrives before the line would. At the mark the line was due in 350.5 s and couldn't turn early safely; the first spare route that beat the line was found 203.5 s after the mark; that drone was within 20 m at 298.1 s (uavsim). We traded speed for never crossing a hard limit. A spare held airborne near the gate is the fix.
:::

::: qa 30 reports for 9 sites? And 23 of 24 isn't 100 %. {#q-reports}
"Reports" counts report packets, not sites. A find is re-sent every 10 s until the GCS acknowledges it with the image, and the same site may be seen by two drones. In every flight, every site we reported reached the GCS; the few undelivered packets are duplicates or re-sends.
:::

::: qa Your connectivity is 80.9 %, but you say zero downtime. {#q-conn}
Two measures. Zero is search-line downtime: line drones on station without a route, 23,491 checks in flight (a), all routed. 80.9 % counts every airborne drone, including spares sent out of range on purpose to search and drones flying home (uavsim). The line is built to be always linked; the spares are built to carry finds home.
:::

::: qa What about the false report on the second layout? {#q-false}
One in six flights, and the first in 19 uavsim flights: the decoder read a 6.1-pixel speck as marker 7 at 418.3 s, and the GCS then dropped the real marker 7 as a duplicate. Real decodes measured 9.3 to 23.8 pixels. The fix, rejecting decodes smaller than the smallest real marker, is known; we didn't fly it because you judge the submitted code.
:::

::: qa Eight finds arrived minutes late. Doesn't that break the 10-second rule? {#q-late}
For those eight, yes: 8 of 55, 86 to 579 s late (uavsim). They were found by spares searching outside radio range, the 31 % of the forest the line never covers. We chose to search there rather than leave it unsearched; the images were carried home, so nothing was lost. Finds under the line met the 10 s limit.
:::

## Safety {#safety}

::: qa Have you ever broken separation in uavsim? {#q-rsafe15}
Yes, twice before the hand-in, both reported in our Stage 2 report. Flight B: a runner fault on older code made our runner cut off 11 autopilots; 1.04 m, no contact; fixed and re-flown at 23.14 m. Q4, at R_SAFE 15 on older code: two returning drones met at the apron entry, 12.79 m; fixed, shown in the twin at 20.02 m, but not re-flown in uavsim. On the submitted code, all six finale flights: zero samples below R_SAFE, closest 24.75 m. In the twin, R_SAFE 15 on the submitted code kept 20.01 m over 5 seeds.

*Evidence:* Stage 2 report §8; twin sweep `rsafe15`. (If an R_SAFE 15 uavsim finale flight has landed by the day, use its numbers instead.)
:::

::: qa Why is your closest pair always about 25 m? {#q-25}
Because separation is planned, not reacted to: slots and layers keep R_SAFE plus a 5 m buffer, 25 m, checked before take-off. The closest pairs happen over the apron with one drone on the return layer and one climbing (uavsim flight (a): drones 1 and 13 at 542 s, about 45 m and 20 m up).
:::

::: qa What happens if two drones are about to collide anyway? {#q-filter}
Every setpoint passes our filter, and the backend accepts nothing else. It predicts the closest approach to every neighbour it hears over the next 6 s; if any would come inside 25 m, it picks a velocity from 16 headings × 4 speeds plus climb, hold or descent that avoids all of them, each drone taking half the avoidance, like ORCA. In flight (a) it acted 251 times, mostly over the apron (uavsim).
:::

::: qa Why do you refuse RTL? Isn't that a safety feature? {#q-rtl}
RTL flies straight home at its own height, ignoring our altitude layers and the one-at-a-time apron, so it could cross the line or a lander. In uavsim "home" is the forest centre. Our drones always fly a planned route home on the return layer and land on their own pad; every sortie fits T_MAX by construction, so a battery-driven RTL is never needed.
:::

## Design choices {#design}

::: qa Why not CBBA or an auction for roles? {#q-cbba}
Auctions need consensus messages, and the radio is what the evaluators attack. Our routine assignment, who enters the line next, is a roster every drone computes from the manifest with no message, so it kept running through the 90 s GCS outage, with a hand-over during it (uavsim). We assign only rare events on demand, centrally: a lost drone's turns, bridges, emergencies.
:::

::: qa A line is fragile: one loss cuts everyone behind it. {#q-line}
True in topology, and we measured it: losing the gate cut every route. We made it robust in time instead: the loss is detected, a bridge refills the gap, and finds wait on board meanwhile. Result: routes back in 82.2 s and 266.6 s, no report lost (uavsim). A meshier shape would spend more drones on reach and cover less.
:::

::: qa Is it centralised? What if the GCS dies? {#q-central}
Planned centrally, flown independently. If the GCS goes silent, the line keeps rotating on its clock and finds wait on board; we flew a 90 s GCS outage with a hand-over during it (uavsim). Without the GCS nothing new can be planned (no bridges, no emergencies) until it returns.
:::

::: qa How does it scale to 50 or 100 drones, or a bigger area? {#q-scale}
The designer sizes the line from R_COMM, T_MAX and the area; more drones give more spares or a second line. A bigger area needs a longer line: hops grow linearly, and in our model a report takes milliseconds per hop, so latency is not the limit; the limit is that a line of 95 m hops reaching further needs more drones in rotation. In the twin we flew fleets of 16 and 20 instead of 24 with no hard-constraint event. We have not flown more than 24 drones, and I wouldn't claim numbers beyond that.
:::

::: qa What if R_COMM is so small no line fits? {#q-infeasible}
The designer tries R_COMM in 5 m steps up to the 100 m ceiling, the nearest feasible range, or refuses to start and says why. It never flies a line that fails its separation or battery checks.
:::

::: qa How do drones agree on time without messages? {#q-time}
Every drone reads GPS time from its own autopilot, and the step times are a function of the parameters and manifest everyone holds. On hardware, flight-controller and companion clocks would be synchronised and the offset measured on the bench; a few hundred milliseconds moves a slot by a few metres, inside the 5 m buffer. See [Hardware: time](hardware.html#time).
:::

## Evidence and statistics {#evidence}

::: qa Six flights is not statistics. How confident are you? {#q-stats}
Agreed: one uavsim flight per case, because each 1 km flight takes about 10 hours to simulate. The repetitions come from our twin, the same GCS, agent, planner and radio code on modelled aircraft: 80 flights for Stage 2 and 75 more for the finale over 15 cases, none with a hard-constraint event. From 80 event-free flights, the 95 % upper bound on the rate of such an event is 3.7 % per flight. And the two simulators agree where compared: 7 of 11 quantities equal or within 5 s.

*Evidence:* [Numbers: twin](numbers.html#twin).
:::

::: qa What is the twin, and why should we trust it? {#q-twin}
The same autonomy code flying kinematic aircraft instead of ArduPilot SITL, with modelled detection instead of rendered frames. It runs a mission in minutes instead of hours, so we use it for many seeds and for screening changes; uavsim proves what depends on the aircraft: separation, flight times, landing and detection in rendered frames. We always say which one a number comes from.
:::

::: qa Can you show us the logs or re-run it? {#q-reproduce}
Yes. Every flight's archive is on this laptop (backup slide 20). The bag check recomputes separation, geofence and sortie times from your own pose log in about a minute: `python tools/uavsim_bag_check.py <archive> --r-safe 20 --t-max-s 1200`. A twin re-run takes minutes; a 300 s uavsim flight takes about 65 minutes of compute.
:::

## Hardware and regulation {#hw}

::: qa How would this work on real drones? {#q-hardware}
Only the backend changes: the autonomy already speaks MAVLink to ArduPilot in GUIDED mode and reads camera frames over ROS 2. Each drone gets a companion computer on a Pixhawk-class controller and a mesh radio. The first job is to measure that radio and set R_COMM from it, then a ladder from bench tests to a full conveyor within line of sight. See [Hardware](hardware.html).
:::

::: qa Real radios aren't discs. What changes? {#q-realradio}
Range becomes uneven with terrain and antennas, so R_COMM must be measured and set with margin; the designer already starts at 0.8 × R_COMM. ETX routing and per-link error estimates adapt to worse links, and store-and-forward covers gaps. What we cannot claim is how a real radio behaves until we measure one.
:::

::: qa Is this legal in India? What about BVLOS? {#q-dgca}
Within visual line of sight, in a green zone, with registered drones and certified pilots, the ladder up to the full conveyor can be flown under the Drone Rules 2021. The full mission is beyond visual line of sight, which needs specific permission; the Ministry granted experimental BVLOS exemptions to 20 consortia in 2021, and DGCA is preparing a framework. We would apply through Digital Sky. See [Regulation](regulation.html).
:::

::: qa Raspberry Pi or Jetson? {#q-compute}
For ArUco detection, a Raspberry Pi 5 class computer: it is classical image processing, and the Pi is lighter and draws less power, which matters because every watt comes out of T_MAX. A Jetson pays off only with a learned detector, which the competition's ArUco task doesn't need; for real people it would ([detecting people](hardware.html#detector)). The open job is to measure the frame rate on the board.
:::

::: qa Real sites are not ArUco plates. How would you detect people? {#q-detector}
With a trained detector, RGB plus thermal, on a Jetson-class computer, trained on aerial search-and-rescue data such as HERIDAL or WiSARD. Detectors give false alarms, so each find goes to the GCS as an image crop for an operator to confirm, which our pipeline already does within 10 s. Detection is one module; nothing else changes. One real consequence: our uavsim camera gives about 10 px per metre at 20 m, too coarse for a person, so the real camera's resolution and footprint would go back into the line designer. Details: [Hardware](hardware.html#detector).
:::

## If you don't know {#unknown}

::: qa A question you can't answer {#q-unknown}
"I don't have that number with me; it is in [the flight's README / the log], and I can show it after the session." Or: "We haven't tested that; here's how we would." Never invent a number.
:::
