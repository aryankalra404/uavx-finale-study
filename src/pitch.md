# 1. The pitch, slide by slide

<p class="lead">All 19 main slides and the 4 backups, in deck order. For each: the slide as it looks, what is on it, the words to say (the deck's speaker notes, word for word), the time window, the cue, the one point the judges must take away, and the questions it invites, with short answers. Numbers link to <a href="numbers.html">Every number explained</a>.</p>

<nav class="jump" aria-label="Jump to a slide"><a href="#s1">1</a><a href="#s2">2</a><a href="#s3">3</a><a href="#s4">4</a><a href="#s5">5</a><a href="#s6">6</a><a href="#s7">7</a><a href="#s8">8</a><a href="#s9">9</a><a href="#s10">10</a><a href="#s11">11</a><a href="#s12">12</a><a href="#s13">13</a><a href="#s14">14</a><a href="#s15">15</a><a href="#s16">16</a><a href="#s17">17</a><a href="#s18">18</a><a href="#s19">19</a><a class="bk" href="#s20">B20</a><a class="bk" href="#s21">B21</a><a class="bk" href="#s22">B22</a><a class="bk" href="#s23">B23</a></nav>

## The shape of the talk {#shape}

| Block | Slides | Time | What the judges should have by the end |
|---|---|---|---|
| Problem and assumptions | 1–3 | 0:00–1:55 | The hard part is staying connected, not searching; our radio model and truth boundary are stated up front |
| Literature and method | 4–8 | 1:55–6:45 | One structure (a rotating line) replaces separate searchers, relays and swaps; it runs on a clock |
| Results (a)–(f) | 9–16 | 6:45–16:55 | Every criterion has a uavsim video and the same five key metrics |
| Hardware, limits, summary | 17–19 | 16:55–19:25 | A credible path to real drones; honest failure counts; one number per criterion |
| Spare | — | 19:25–20:00 | 35 s of margin before the hard stop |

The spoken notes run about 12.5 minutes at 140 words a minute; with the videos and slide changes the talk lands near 17–19 minutes. If a rehearsal runs over 19:30, cut words, not slides. Slides 9 and 10 (105 s each) are where time is easiest to recover: stop the videos early.

::: warn One wording fix to make when speaking
On slide 8 the notes say "Against our earlier design with separate roles, this one structure took reports within ten seconds from 0.2 to 7.4 of ten". Those are **twin** numbers (seeds 1–5); the slide says so but the spoken line does not. Say "in our twin" there, as the house rule is to name the simulator beside every number.
:::

## Slide 1 · Cover {#s1}

<p class="slidehead"><b>0:00–0:25</b> (25 s) · sets up all six criteria</p>
<figure class="slide"><img src="img/slides/s01.jpg" alt="Slide 1: C-DAWN cover" loading="lazy"><figcaption>Slide 1. The band under the title is the idea in one picture: GCS tower, amber gate relay, the line turning about it.</figcaption></figure>

**On the slide.** Title "C-DAWN: Coordinated search, relay and battery rotation in a single UAV formation"; Team Hackatoons; IIT Bombay, 17 December 2026; the footnote "All results from uavsim on the submitted code (c68721a); recordings unedited".

::: say
Good morning. We are Team Hackatoons, and this is C-DAWN: coordinated search, relay and battery rotation in a single UAV formation. Everything you will see today is the organisers' own simulator, uavsim, running the code we submitted, tag stage2-submission, commit c68721a, recorded unedited. The code, every log and every archive are on this laptop. The band below the title is the core idea: a tower for the ground station, an amber gate relay, and a line of drones that rotates about it to sweep the forest. Every drone in it searches, and every drone in it is a relay.
:::

::: cue
Sweep your hand along the arrow on the picture as you say "like a clock hand". (The phrase itself comes on slide 6; on the cover, sweep as you say "rotates about it".)
:::

::: take
Everything shown is the organisers' simulator running the code we submitted, unedited; and every drone both searches and relays.
:::

### Likely questions {#s1-q}

::: qa Is c68721a the code you submitted on 2 December? {#qp1-1}
Yes, in everything that flies. The tag `stage2-submission` is `c68721a`. It differs from the commit named in the Stage 2 report, `9a820cc`, only in documents and three demo-video scripts that are never flown: there is no change under `cdawn/`, `scenarios/`, `scripts/` or `requirements*.txt` (`git diff --stat 9a820cc c68721a`). See [Q&A: code version](qa.html#q-version).
:::

::: qa What does "unedited" mean if the videos are sped up? {#qp1-2}
We keep every Nth frame at one constant rate and cut nothing; the sim clock is on screen and the speed is printed under each video (for example ×37.7 for flight (a)). That is what the organisers' guidelines ask: real simulation output, unedited, clock visible, speed stated.
:::

## Slide 2 · Problem {#s2}

<p class="slidehead"><b>0:25–1:15</b> (50 s) · frames the weights</p>
<figure class="slide"><img src="img/slides/s02.jpg" alt="Slide 2: problem and evaluation weights" loading="lazy"><figcaption>Slide 2. Left: the world and the limits. Right: the organisers' six weights.</figcaption></figure>

**On the slide.** Headline: report each site within 10 s at ranges to 1.2 km, with 100 m radios. Tiles: 1 km² forest with 10 sites appearing at random over 30 min; 24 Iris quadcopters with one RGB camera each; R_COMM 100 m, about 12 hops to the far corner; T_MAX 20 min, shorter than the mission; R_SAFE 20 m; 10 s from detection to image at the GCS. The disturbances that may be injected. The weights 25 / 25 / 20 / 15 / 10 / 5 %.

::: say
The problem: a one-kilometre forest, ten sites that appear at random over thirty minutes, and every find must reach the ground station with its image within ten seconds. But the radio reaches only 100 metres, a battery lasts 20 minutes, and drones must stay 20 metres apart. The far corner is about twelve radio hops from the GCS. So the hard part is not searching. It is searching while staying connected, through battery changes, failures and changed parameters. On the right are your weights: half the marks are mission completion and communication resilience, and that is where most of our evidence goes.
:::

::: take
The hard part is not searching; it is searching while staying connected. Half the marks (25 + 25 %) sit there.
:::

### Likely questions {#s2-q}

::: qa Why "about 12 hops"? {#qp2-1}
The GCS stands at x = −615 m, west of a forest that spans −500 to +500 m. The far corners are about 1.22 km away, which at 100 m per hop is about 12 hops. The farthest a site can be is therefore about 12 relays from the GCS, and the report and its 16 kB image must cross them in under 10 s.
:::

::: qa Is the 10 s for the report alone or with the image? {#qp2-2}
With the image. The organisers' 29 October Q&A says the detection must reach the GCS within 10 s and the captured image must be available within that limit; post-processing does not count. Our "within 10 s" counts a find only when its image is complete at the GCS.
:::

## Slide 3 · Assumptions {#s3}

<p class="slidehead"><b>1:15–1:55</b> (40 s) · required by the guidelines ("assumptions clearly stated")</p>
<figure class="slide"><img src="img/slides/s03.jpg" alt="Slide 3: modelling assumptions" loading="lazy"><figcaption>Slide 3. Six boxes: radio model, connectivity, information, no hard-coded values, batteries, sensing and area.</figcaption></figure>

**On the slide.** Radio model (uavsim has none): links only within R_COMM, read live and capped at 100 m; path-loss exponent 2.2; 10 dB SNR at the range edge; BPSK; 2 Mbit/s per link; 4 retries per hop; report 40 B, image 16 kB. Connectivity: a chain of drones each within R_COMM of the next back to the GCS, checked about once a second. Information: own camera, own telemetry, radio, manifest; never ground truth (a test fails the build). No hard-coded world values. Battery swap 90 s on the drone's own pad; never RTL. Sites identified only by their ArUco plate in our own RGB frames at 20 m; geofence as confirmed on 30 November.

::: say
Our assumptions, up front. uavsim has no radio, so every packet passes through our radio model: a link only within R_COMM, standard path loss, four retries a hop. When I say linked, I mean a chain of drones, each within R_COMM of the next, back to the GCS. A drone knows only its own camera, its own telemetry, the radio and your manifest, never ground truth, and a test fails our build if that is ever broken. No world value is typed into the code, which is why a changed .yaml runs unmodified. A battery swap takes 90 seconds on the pad, and we never use RTL.
:::

::: take
Our communication results measure our own radio model, stated openly, and nothing in the code knows the answer.
:::

### Likely questions {#s3-q}

::: qa If you wrote the radio model, can't you make it say anything? {#qp3-1}
It is deliberately pessimistic and simple: no link beyond R_COMM at all, standard log-distance path loss (exponent 2.2, close to free space for air-to-air), BPSK bit errors, and the evaluators' bit-error and packet-loss settings added on top. There is no side channel: the GCS and the drones exchange nothing outside it, so the 25 % for communication measures this model alone. The values are in one scenario file, marked as assumptions. Full answer: [Q&A: radio realism](qa.html#q-radio).
:::

::: qa Why 90 s for a battery swap? {#qp3-2}
It is an assumption (graded "A" in our scenario file): the organisers do not specify recharge. The design does not depend on its exact value; the line designer takes it as an input when it sizes the fleet (how many drones must be on the pads so one is always ready).
:::

::: qa Why never RTL? {#qp3-3}
Return-to-launch flies straight home at the autopilot's own height, ignoring our altitude layers and the one-at-a-time apron rule, so it could cross other drones. In uavsim "home" is also not our pad. Every drone instead flies its planned route home on the return layer and lands on its own pad from the manifest. RTL is refused in code.
:::

## Slide 4 · Literature review {#s4}

<p class="slidehead"><b>1:55–2:55</b> (60 s) · required by the guidelines; supports innovation (5 %)</p>
<figure class="slide"><img src="img/slides/s04.jpg" alt="Slide 4: literature review table" loading="lazy"><figcaption>Slide 4. Six areas, the closest prior work, what it does, and what C-DAWN does differently. Details of each work: <a href="prior-art.html">Prior art</a>.</figcaption></figure>

**On the slide.** A table of six rows: coverage planning (Galceran & Carreras 2013; Cabreira et al. 2019), relay placement and connectivity (Burdakov et al. 2010; Zavlanos et al. 2011), persistent coverage with recharging (Nigam et al. 2012), task allocation (Choi, Brunet & How 2009, CBBA), delay-tolerant delivery (Fall 2003; Zhao et al. 2004; De Couto et al. 2003, ETX), collision avoidance (van den Berg et al. 2011, ORCA; Wang, Ames & Egerstedt 2017). Footer: "No single component is claimed as novel. The contribution is their integration under the 10 s reporting and 20 min endurance limits, implemented and measured."

::: say
Where this sits. Coverage planning, in the surveys by Galceran and by Cabreira, plans paths for a given set of drones. Relay work, like Burdakov's relay positioning or Zavlanos' connectivity control, keeps a network connected while others search. Persistent surveillance, like Nigam's, handles refuelling, and CBBA allocates tasks by auction. Each solves one piece, and in a swarm the pieces fight: relays run out of battery, searchers fly out of range, and auctions need the radio you are trying to protect. Our difference is to make them one structure. The searchers are the relay. The battery rotation is a clock every drone computes from the same roster. And separation is planned into the formation, with a reactive filter, the same idea as barrier certificates or ORCA, used only as the last line.
:::

::: take
Each prior piece solves one problem; in a swarm they conflict. C-DAWN makes them one structure, and claims the integration, not any single component.
:::

### Likely questions {#s4-q}

::: qa What is actually new, then? {#qp4-1}
The integration under these two limits: one geometry that is at once the search pattern, the relay chain and the separation plan, rotated through battery cycles by a clock that needs no message. We do not claim novelty for coverage planning, ETX, store-and-forward or reciprocal avoidance; we use them. Measured against our own earlier separate-roles design (twin, seeds 1–5), reports within 10 s went from 0.2 to 7.4 of 10 and separation breaches from 4.2 to 0 per flight. See [Prior art: what is new](prior-art.html#new).
:::

::: qa Why not CBBA or an auction? {#qp4-2}
Auctions need consensus messages, and the radio is the thing under attack (outage, loss, failures). Our turns come from a deterministic roster every drone already holds, so the line keeps rotating with no message at all, as it did through the 90 s GCS outage. We assign on demand only the rare events: a lost drone's turns, bridges and emergencies. See [Q&A: why not CBBA](qa.html#q-cbba).
:::

::: qa Have you checked these citations? {#qp4-3}
Yes; all eleven are real and the venues match. One detail is still open: the volume and page numbers of Wang, Ames & Egerstedt 2017 (IEEE Transactions on Robotics) were not confirmed, which is why the slide gives only authors, year and venue. Full references: [Prior art](prior-art.html#refs).
:::

## Slide 5 · What runs where {#s5}

<p class="slidehead"><b>2:55–3:35</b> (40 s) · Method 1 of 4 · supports fair play and reproducibility</p>
<figure class="slide"><img src="img/slides/s05.jpg" alt="Slide 5: system architecture and truth boundary" loading="lazy"><figcaption>Slide 5. GCS, radio network, 24 identical agents, the dashed truth boundary, uavsim underneath.</figcaption></figure>

**On the slide.** Inputs: manifest and `params.yaml`, read at start and while flying. Ground control station: designs the line for the live parameters, checks it, monitors every drone, re-plans, writes the mission log. Radio network: our model, no side channel. UAV agent × 24: identical code; clock slot, ArUco in its own frames, report then image, safety filter on every command. Truth boundary: own camera, own telemetry, radio, manifest; a test blocks simulator ground truth. Underneath: uavsim (ArduPilot SITL + Gazebo), MAVLink setpoints and telemetry, ROS 2 camera frames; or our twin with the same code.

::: say
Before the method, what runs where. The ground station designs the line, checks it and re-plans. Every packet between it and the drones goes through our radio model; there is no side channel, so the communication results measure the radio alone. Each of the 24 drones runs identical code: its clock slot, marker detection in its own camera frames, and a safety filter on every command. The dashed box is the truth boundary: a drone knows only its own camera, its own telemetry, the radio and the manifest. A test fails the build if any code reaches for the simulator's ground truth. Underneath, uavsim flies the drones over MAVLink and serves the camera frames over ROS 2.
:::

::: cue
Trace left to right: GCS, radio, drones; then point at the dashed boundary.
:::

::: take
Planned centrally, flown independently, and nothing crosses the truth boundary.
:::

### Likely questions {#s5-q}

::: qa Is this centralised or decentralised? {#qp5-1}
Hybrid. The GCS plans the line, the roster and the search routes before take-off and re-plans on events. In flight each drone computes where it must be from GPS time and its own roster entry, with no message needed; the GCS is needed only to change the plan. Decisions that need the whole picture stay central: who takes a lost drone's turn, whether a setting can be flown, which spare reaches an emergency first. See [System: architecture](system.html#architecture).
:::

::: qa How exactly does the test stop ground-truth access? {#qp5-2}
An audit in the test suite fails if anything under `cdawn/autonomy`, `cdawn/comms` or `cdawn/backends` imports our twin's ground truth or reads the organisers' ground-truth files, world, scene or pose topics. A second audit fails if a world value is typed into the code instead of read from the manifest, `params.yaml` or the scenario file. Both run with every test run (817 tests passed at hand-in).
:::

## Slide 6 · Method 1: the line {#s6}

<p class="slidehead"><b>3:35–4:40</b> (65 s) · Method 2 of 4 · relay & role management (20 %), communication (25 %)</p>
<figure class="slide"><img src="img/slides/s06.jpg" alt="Slide 6: rotating line formation" loading="lazy"><figcaption>Slide 6. Drawn to scale from flight (a)'s plan: 11 slots, 95 m apart; pale lines are the same line earlier and later.</figcaption></figure>

**On the slide.** Tiles: 11 slots in the line; 95 m apart (0.95 × R_COMM); 69 % of the forest under the line; near the boundary the line shortens uniformly. Roles: gate relay (slot 1, beside the GCS, relays only); line drones (slots 2–11, search and relay); spares (search outside the line, bridge gaps, respond to emergencies). "Slot count, spacing and timing are computed from the live parameters and manifest, not hand-tuned."

::: say
How we solve it: one line. The gate relay, in amber, holds the first slot beside the GCS. The line drones sit on a straight line that turns about it, sweeping the forest like a clock hand. This is drawn to scale from the plan: 11 slots, 95 metres apart. That is 95 per cent of radio range, so every drone that searches is also a working relay. The pale lines are the same line earlier and later: near the edge the whole line shortens evenly, so no two drones close in. Roles follow position: the gate only relays, line drones search and relay, and the spares, in grey, search the rest of the forest, bridge a gap or answer an emergency. Nothing is hand-tuned: slots, spacing and timing come from the live parameters. The recordings come after the method.
:::

::: cue
Trace the arrow with your hand: the line turns about the gate.
:::

::: take
The search pattern is the relay chain. Holding the formation holds the link.
:::

### Likely questions {#s6-q}

::: qa Why 0.95 and not, say, 0.8 of R_COMM? {#qp6-1}
The designer starts at 0.80 × R_COMM. If no line passes every check there (separation at rest and during every step, hop lengths, pads, geofence, battery, apron), it tries 0.85, 0.90 and 0.95 and keeps the one that flies with the widest covered share (`relay_spacing_fallback` in the scenario file). At R_COMM 100 m that was 0.95; at T_MAX 15 min it was 0.90 (90 m). At 95 m our model's link still has about 10.5 dB SNR, just above the 10 dB edge. See [System: the line designer](system.html#designer).
:::

::: qa Why does the line shorten near the edge instead of bending? {#qp6-2}
Every slot is the tip's position scaled about the pivot, so when the tip would leave the forest the whole ray shrinks by the same factor. Neighbours then stay at the same fraction of their spacing and no two drones close in; a bend would bunch them. The designer checks the closest pair over the whole sweep before take-off.
:::

::: qa Only 69 % of the forest is under the line. What about the rest? {#qp6-3}
The spares search it: each spends a battery on the area the line never reaches, on routes checked in advance for separation, battery, landing place and geofence, and reports when back in range. A late wave searches again after the last site can appear. Finds made out there arrive late (that is 8 of the 55 finds, see [Limitations](limits.html#late)).
:::

## Slide 7 · Method 2: rotation and roles {#s7}

<p class="slidehead"><b>4:40–5:45</b> (65 s) · Method 3 of 4 · relay & role management (20 %)</p>
<figure class="slide"><img src="img/slides/s07.jpg" alt="Slide 7: battery rotation on a shared clock" loading="lazy"><figcaption>Slide 7. One real hand-over from flight (a)'s event log: before (09:58), during (10:14), after (11:38).</figcaption></figure>

**On the slide.** Three rows of drone numbers in slot order. 00:09:58: drone 13 at the gate, drone 0 charged on its pad. 00:10:14: drone 0 takes off into slot 1, each drone advances one slot, drone 3 returns at 45 m to recharge. 00:11:38: drone 1 next on the pad. Footer: 14 of 24 drones rotate through the line on GPS time, from a roster each drone holds. Hand-over period computed at start: judged settings 90.85 s; T_MAX 15 min → 80.0 s; R_COMM 50 m → 74.0 s.

::: say
The mission is longer than a battery, so the line is a conveyor. This is one real hand-over from flight (a), with the drone numbers from its log. At 9:58, drone 13 is the gate and drone 0 is charged on its pad. At 10:14, drone 0 takes off into slot one, every drone steps one slot out, and drone 3 at the tip, the one longest in the air, climbs to 45 metres and flies home to charge. By 11:38 the line is whole again and drone 1 is next. In this flight that happens every 90.85 seconds, but the number is not set by hand: the line designer computes it at start from the parameters. Cut the battery to 15 minutes and it became 80 seconds; halve the radio range and it became 74. It runs on GPS time from a roster every drone already holds, so the line keeps moving even if no message gets through.
:::

::: cue
Walk top row → middle → bottom; point at drone 0 and at drone 3. Then point at the bottom strip: three settings, three periods.
:::

::: take
Battery rotation is a clock, not a negotiation: it meets T_MAX by construction and keeps running with no message.
:::

### Likely questions {#s7-q}

::: qa How is 90.85 s computed? {#qp7-1}
In one sentence: the usable battery time, T_MAX less take-off, the flight home, landing and a reserve, divided by the number of slots, and never shorter than one landing plus one take-off on the apron. Each drone spends N periods on station, so its sortie fits in T_MAX by construction. Details: [System: the period](system.html#period).
:::

::: qa What if a drone is not ready when its turn comes? {#qp7-2}
It does not launch, and its slot stays empty: the hole rides outward one slot per step and leaves at the tip. If the drone was lost, its later turns are handed to a spare at once, and a spare can fly into the hole as a bridge. See [System: loss and bridges](system.html#bridges).
:::

::: qa Two drones on neighbouring pads are 6 m apart. How do you avoid breaching R_SAFE on the apron? {#qp7-3}
One vertical movement at a time on the apron: a take-off and a landing never overlap unless the designer has proved the lander's pad stays clear of the whole departure track. The organisers' review counts a drone as airborne above 1 m, so two simultaneous lifts from neighbouring pads would breach R_SAFE; the schedule never does that. The closest pair in our flights (about 24.8–25 m) was over the apron, but with one drone on the return layer and one climbing, separated vertically.
:::

## Slide 8 · Method 3: comms, faults, safety {#s8}

<p class="slidehead"><b>5:45–6:45</b> (60 s) · Method 4 of 4 · communication, fault recovery, safety, innovation</p>
<figure class="slide"><img src="img/slides/s08.jpg" alt="Slide 8: communication, fault recovery and safety layers" loading="lazy"><figcaption>Slide 8. Three columns and the innovation strip. The strip's numbers are twin.</figcaption></figure>

**On the slide.** Communication: ETX routes retried per hop; short report first, image after; re-sent until the GCS acknowledges; without a route, stored and delivered when reconnected. Fault recovery: loss declared by chain neighbours only where a route is expected; scheduled launches reassigned to a spare immediately; a spare fills the vacant slot as a bridge; if no spare, the line holds one step and shortens from the far end. Safety: altitude layers (search 20 m, return 25 m higher, outer search above both); one vertical movement at a time on the apron; every setpoint through a closest-approach filter (radius ≥ R_SAFE); geofence margins in planning; RTL disabled. Innovation strip (twin, seeds 1–5): reports within 10 s 0.2 → 7.4 of 10; separation breaches 4.2 → 0 per flight.

::: say
Three layers sit on top. Communication: packets take the route with the fewest expected transmissions and retry hop by hop; the short report goes before the image, and a find is re-sent until the GCS acknowledges it. A drone out of range simply keeps it. Faults: a drone is judged lost by its chain neighbours, and only where a route should exist; its turns pass to a spare at once and a spare flies into the hole. Safety: searchers at 20 metres, returning drones 25 metres higher, one vertical move at a time on the apron, and every setpoint passes a closest-approach filter. Against our earlier design with separate roles, *in our twin*, this one structure took reports within ten seconds from 0.2 to 7.4 of ten, and separation breaches from 4.2 to zero.
:::

::: warn
"In our twin" is added above; the deck's notes leave it out. Keep it in.
:::

::: take
Connectivity and separation are designed in; the reactive layers are only the fallback.
:::

### Likely questions {#s8-q}

::: qa What is ETX and why not shortest hop count? {#qp8-1}
ETX is the expected number of transmissions, including retries, to cross a link: 1 / (1 − packet error rate). Summed along a path it prefers two good hops over one marginal one. De Couto et al. showed it can double throughput over hop count on a real mesh. We weight each link with ETX and run Dijkstra from the GCS every tick. See [System: routing](system.html#etx).
:::

::: qa How does a drone know it is "judged lost" fairly, and not just out of range? {#qp8-2}
The GCS only treats silence as evidence where a route to that drone should exist: it checks whether the drone's last reported position lies in radio reach of a neighbour that reports not hearing it. An outer-search drone sent out of range on purpose raises no alarm. When the evaluators switch a drone off from our panel, the GCS issued the command and knows at once. See [Q&A: detection](qa.html#q-detect).
:::

::: qa What does the "closest-approach filter" actually compute? {#qp8-3}
For every airborne neighbour heard on the radio it predicts the closest point of approach over the next 6 s. If any pair would come inside R_SAFE + 5 m, it scores a set of candidate velocities (16 headings × 4 speeds, and climb, hold or descent) against all neighbours at once, each drone taking half the avoidance (reciprocal velocity obstacles, as in ORCA), with a small bias to turn right in head-on encounters. Then it keeps the drone's stopping point 1 m inside the geofence. Every setpoint is built by this filter: the backend accepts nothing else. See [System: safety filter](system.html#safety).
:::

## Slide 9 · (a) Stage 2 scenario {#s9}

<p class="slidehead"><b>6:45–8:30</b> (105 s) · criterion (a) mission completion, 25 % · flight `fin_a_b100`</p>
<figure class="slide"><img src="img/slides/s09.jpg" alt="Slide 9: Stage 2 scenario, 9 of 10 sites" loading="lazy"><figcaption>Slide 9. Whole-mission video at ×37.7: sim clock 00:00:16 → 00:47:00 in 74 s, every 34th frame kept.</figcaption></figure>

**On the slide.** 9 of 10 sites found, 0 false; 0.43 s median, find to GCS. Key events: 00:00–05:00 lift-off one at a time; from 10:00 the line rotates through the forest; throughout, spares search the rest. Key metrics: mission completion 46.5 min; packet loss 3.2 %, reports 30/30; comms downtime 0 s (search line); min separation 24.99 m (limit 20 m); geofence violations 0. [Numbers explained](numbers.html#n9).

::: say
Now the results, one criterion at a time, every video your Gazebo running our submitted code, unedited: we only keep every Nth frame at one constant rate. The sim clock is bottom-right and the speed is under each video. A drone is tiny at this scale, so watch the coloured lines: each is one drone's recent path. [play] Criterion (a), your Stage 2 scenario. The drones lift off the apron at the left, one at a time, and the line starts to sweep. [after about 20 s] Nine of ten sites found, no false reports, and all nine reached the GCS with their image inside ten seconds, median 0.43 seconds. Zero seconds of downtime on the search line, closest pair 24.99 metres against 20, no geofence violation. The key metrics sit in the same place on every result slide.
:::

::: cue
Whole mission, 74 s at ×37.7. Let it run about 20 s, then talk over it; stop it if time is short.
:::

::: take
In the organisers' scenario, every site we found reached the GCS with its image in under a second (median 0.43 s), with no safety limit crossed.
:::

### Likely questions {#s9-q}

::: qa Why only 9 of 10? {#qp9-1}
Marker 2 appeared at 1771.8 s (29.5 min) in the south-west corner, a corner the line had just swept, and no camera saw it before the mission ended. It is a coverage-timing miss, not a lost report: nothing was dropped on the radio. Both flights with the judged parameters on this layout miss it; the T_MAX 15 and R_COMM 50 flights, whose lines run on different timing, found it. Full answer: [Q&A: why 9 of 10](qa.html#q-nine).
:::

::: qa "0 s downtime" — but your connectivity is only 80.9 %? {#qp9-2}
Two different measures. "Search-line downtime" is the time any line drone on station had no route to the GCS, checked about once a second: zero, over 23,491 checks. 80.9 % is connectivity over *all* airborne drones, including spares sent out of range on purpose to search, and drones flying home. The line is designed to be always linked; the spares are designed to carry finds home. See [Numbers: downtime](numbers.html#n-downtime).
:::

::: qa Why 30 reports for 9 sites? {#qp9-3}
"Reports" counts report packets, not sites. A find is re-sent every 10 s until the GCS acknowledges it with its image complete, and the same marker can be seen by more than one drone. All 30 report packets and all 480 image fragments (16 per report) arrived.
:::

::: qa How long did finding take, from when a site appeared? {#qp9-4}
Mean 306.7 s from appearance to detection in this flight. The backup slide 23 lists each site. The fastest was marker 6 (found 105.1 s after it appeared); the slowest was marker 7 (618.5 s); marker 4 was there from the start and was found at 310.5 s, when the line first reached it.
:::

## Slide 10 · (b) Changed .yaml {#s10}

<p class="slidehead"><b>8:30–10:15</b> (105 s) · criterion (b), mission completion with changed parameters · flights `fin_b_tm15_s1734` and `fin_b_r50_s1734`</p>
<figure class="slide"><img src="img/slides/s10.jpg" alt="Slide 10: changed parameters, unmodified code" loading="lazy"><figcaption>Slide 10. Left T_MAX 15 min (×50.3), right R_COMM 50 m (×54.4); each clip 60 s.</figcaption></figure>

**On the slide.** T_MAX 20 → 15 min: 9 slots, a hand-over every 80.0 s. R_COMM 100 → 50 m: 14 slots, 47.5 m apart, 18 drones rotating. Table: T_MAX 15: 10 of 10, 9 in 10 s, 49.6 min, packet loss 5.8 %, reports 23/24, 0 s downtime, 25.05 m, 0 fence. R_COMM 50: 8 of 10, 6 in 10 s, 53.3 min, 4.5 %, 25/27, 0 s, 24.91 m, 0. [Numbers explained](numbers.html#n10).

::: say
Criterion (b): we changed your .yaml and ran the same code, no retuning. Left, the battery cut from 20 to 15 minutes: the designer re-sizes the line on its own, 9 slots and 80-second steps instead of 11 and 91. All ten sites, longest sortie 861.5 seconds against the new 900 limit. Right, radio range halved to 50 metres: 14 slots, 47.5 metres apart, 18 drones rotating; you can see the denser line near the GCS. Eight of ten sites, because a shorter line leaves gaps, but zero search-line downtime and every hard limit held in both flights.
:::

::: cue
Play the left clip about 15 s, then the right one about 15 s. Each clip is 60 s; stop them early.
:::

::: take
Same code, changed .yaml, no retuning: the designer re-sized the line by itself and every hard limit held.
:::

### Likely questions {#s10-q}

::: qa Why did T_MAX 15 find 10 of 10 when the judged setting found 9? {#qp10-1}
Timing on this layout, not a better design, and say so. Marker 2 appears at 1771.8 s in the south-west corner. The T_MAX 15 line (9 slots, 80 s steps) sweeps on different timing and found it at 2079.0 s (the R_COMM 50 flight also found it, at 1932.3 s); the judged line had just swept past. See [Q&A](qa.html#q-tmax15).
:::

::: qa Why only 8 of 10 at R_COMM 50? {#qp10-2}
Coverage. With hops of 47.5 m the 14-slot line covers about half the forest (50 %, against 69 % at 100 m). Markers 6 and 7 were never under a camera: from the organisers' pose log, the closest pass at search height after each appeared was 72.5 m and 31.6 m, and the camera's footprint reaches 31.1 m either side. Nothing was lost on the radio.
:::

::: qa Reports 23/24 and 25/27: so you lost reports? {#qp10-3}
Report packets, not sites. In both flights the GCS received every site that was reported (10 of 10 and 8 of 8); the undelivered packets are duplicates or re-sends of finds that also arrived another way. Packets that sit in a store-and-forward queue longer than the 300 s time-to-live are dropped by design.
:::

::: qa Who chose these new values? Would it work for the judges' own .yaml? {#qp10-4}
We chose T_MAX 15 and R_COMM 50 because they are the two changes that most stress the design; the organisers may supply their own. The designer accepts any values: where no safe line exists it flies the nearest feasible radio range or refuses to start and says why, instead of flying something unsafe. In the twin, 75 flights over 15 cases (R_COMM 50/75, R_SAFE 15/25, T_MAX 15/25, fleet 16/20, 6 or 14 sites, disturbances) had no hard-constraint event.
:::

## Slide 11 · (c) Communication resilience {#s11}

<p class="slidehead"><b>10:15–11:35</b> (80 s) · criterion (c) communication resilience, 25 % · flight `fin_cdef_s1734`</p>
<figure class="slide"><img src="img/slides/s11.jpg" alt="Slide 11: GCS radio off and packet loss" loading="lazy"><figcaption>Slide 11. Excerpt at ×5.1: sim clock 00:10:19 → 00:12:29 in 26 s, every 6th frame kept.</figcaption></figure>

**On the slide.** Key events: 10:30–12:00 GCS radio off, the line continues on its clock schedule; 11:45 a scheduled hand-over proceeds, detections held on board; 12:00 radio restored, GCS re-plans immediately. Big numbers: 29/29 reports delivered, including 150 s of 20 % loss; 89.7 % line checks with a route, including the outage. Key metrics: 47.5 min; packet loss 2.0 %, reports 29/29; comms downtime re-routed in 82.2 / 266.6 s; min separation 24.84 m; geofence 0. [Numbers explained](numbers.html#n11).

::: say
Criteria (c) to (e) come from one flight with all five disturbances injected. This excerpt is the GCS radio switched off for 90 seconds, at five times speed. [at 0:02] The GCS goes silent. Watch the line: it keeps flying its clock schedule, and at about 0:17 a hand-over still happens, because no message is needed. Finds wait on the drones. [at 0:20] The radio is back and the GCS re-plans at once. Later in this flight, 20 per cent packet loss on every link for two and a half minutes. Across the whole flight, every report reached the GCS: 29 of 29; no report was lost.
:::

::: cue
Excerpt 26 s at ×5.1. GCS off at 0:02 (10:30), hand-over at 0:17 (11:45), GCS back at 0:20 (12:00).
:::

::: take
With the ground station silent the swarm still rotated batteries on its clock, and no report was lost through the outage or 20 % packet loss.
:::

### Likely questions {#s11-q}

::: qa The guideline says "during recharging manoeuvres and node failures". Where is that? {#qp11-1}
Recharging: a scheduled hand-over (drones leaving to recharge, a fresh one entering) happened inside the GCS outage at 11:45, and 31 hand-overs ran on the clock over the mission. Node failures: the same flight lost a line drone at 15:30 and the gate relay at 25:30; slides 13 and 14 show the routes coming back. The 29/29 covers the whole flight, all of it.
:::

::: qa Why is "line checks with a route" 89.7 % if no report was lost? {#qp11-2}
Because 89.7 % includes the 90 s when the GCS radio was off (no route to a silent GCS can exist) and the minutes after each drone loss before the bridge arrived. Reports made while unrouted waited on board and were delivered when the route returned; that is store-and-forward working as designed.
:::

::: qa What happens to a report when there is no route at all? {#qp11-3}
It stays in the drone's queue (or the furthest node it reached) and is retried each tick; the drone also re-sends it every 10 s until the GCS acknowledges the image. A queue gives up a packet only after 300 s; an unacknowledged find is then sent again.
:::

## Slide 12 · (d) Relay and role management {#s12}

<p class="slidehead"><b>11:35–12:50</b> (75 s) · criterion (d) autonomous relay & role management, 20 % · flight `fin_cdef_s1734`</p>
<figure class="slide"><img src="img/slides/s12.jpg" alt="Slide 12: relay hand-overs and emergency spare" loading="lazy"><figcaption>Slide 12. Excerpt at ×12.0: sim clock 00:21:59 → 00:27:17 in 26 s, every 12th frame kept.</figcaption></figure>

**On the slide.** Key events: 22:10 emergency region marked at (−300, −300), lower left; 25:42 a spare launches for the emergency, the line continues its sweep; 27:08 first drone within 20 m of the region. Big numbers: 32 hand-overs, 31 on the clock, 1 after a loss; 298.1 s from emergency mark to first drone within 20 m. [Numbers explained](numbers.html#n12).

::: say
Criterion (d), relay and role management. This excerpt is at twelve times speed. [at 0:01] The operator marks an emergency region at minus 300, minus 300, lower left of the forest. The line keeps sweeping; a spare is sent once its checked route beats the line, and [near the end] it arrives, first drone within 20 metres 298 seconds after the mark. Across this mission, 32 relay hand-overs: 31 on the shared clock and one re-assigned after a loss, with no operator input.
:::

::: cue
Excerpt 26 s at ×12.0. Emergency mark 0:01 (22:10); gate relay off 0:18 (25:30); spare launches 0:19 (25:42); within 20 m at 0:26 (27:08).
:::

::: take
Roles change with no negotiation and no operator: 31 hand-overs ran on the clock, the one after a loss was re-assigned at once, and a spare answered the emergency.
:::

### Likely questions {#s12-q}

::: qa 298 s is five minutes. Why so slow? {#qp12-1}
Because a spare is sent only when its checked route arrives before the line would. At the mark the line was due over the region in 350.5 s and could not turn early safely. The first spare route that passed every separation, battery and geofence check and still beat the line was found 203.5 s after the mark; the spare (drone 17) launched at 25:42, was within 20 m at 298.1 s and directly over the region at 333.6 s. We traded speed for never crossing a hard limit; holding one spare airborne near the gate is the mitigation. See [Q&A](qa.html#q-emergency).
:::

::: qa What exactly is "a hand-over"? {#qp12-2}
One conveyor step: a fresh drone takes off into the gate slot, every drone moves one slot out, and the tip drone leaves to recharge, so every relay position changes hands. 31 such steps ran on the shared clock. The 32nd counted is the lost line drone's next launch turn, handed to a spare (drone 16) at the moment of the loss.
:::

## Slide 13 · (e) Fault recovery {#s13}

<p class="slidehead"><b>12:50–14:05</b> (75 s) · criterion (e) fault recovery & reconfiguration, 15 % · flight `fin_cdef_s1734`</p>
<figure class="slide"><img src="img/slides/s13.jpg" alt="Slide 13: gate relay lost, line re-routed" loading="lazy"><figcaption>Slide 13. Excerpt at ×5.1: sim clock 00:25:19 → 00:27:07 in 21 s, every 5th frame kept.</figcaption></figure>

**On the slide.** Key events: 25:30 gate relay (slot 1, beside the GCS) switched off; 26:05 a spare launches from the apron as a bridge into the gate slot; 26:52 every line drone routed again, and stays routed. Big numbers: 82.2 s gate relay lost → line routed; 266.6 s line drone lost (15:30) → routed. [Numbers explained](numbers.html#n13).

::: say
Criterion (e), the hardest moment: the gate relay, the drone every packet passes through, is switched off. [at 0:02] It is detected in 0.2 seconds, and every line drone loses its route at once. [at 0:09] A spare launches from the apron as a bridge into the gate slot. [at 0:18] Every line drone is routed again, and stays routed, 82 seconds after the loss. Earlier in the same flight a line drone was switched off: routes were back in 267 seconds as the spare climbed into place.
:::

::: cue
Excerpt 21 s at ×5.1. Gate off 0:02 (25:30); bridge launch 0:09 (26:05); all routed 0:18 (26:52).
:::

::: take
Lose the single point every packet passes through, and the whole line is routed again in 82 s with no operator.
:::

### Likely questions {#s13-q}

::: qa How can you detect a loss in 0.2 s? {#qp13-1}
Be exact here. In this flight the drones were switched off through our evaluators' panel, so the GCS, which issued the command, declared the loss at once; 0.2 s is the drone's silence when it was declared lost. For an unannounced failure (a dead radio, a crash), the GCS judges loss from silence, at least the 5 s heartbeat timeout and longer when links are lossy, and only where a route to the drone should exist. The recovery that follows (turns handed over, bridge ordered) is the same either way. See [Q&A: detection](qa.html#q-detect).
:::

::: qa Why 82 s and not 10? {#qp13-2}
A spare must take off from the apron under the one-at-a-time rule (the take-off alone is about 26 s to the search layer and entry point), then fly to the gate slot at one separation above it. The bridge was ordered 11.9 s after the loss, launched 35 s after it, and the whole line was routed 82.2 s after it. Launching a bridge and a replacement together, or holding one spare airborne near the gate, would shorten it; neither is in the submitted code.
:::

::: qa Why did the mid-line loss take 266.6 s, three times longer? {#qp13-3}
No spare was free when it happened: the bridge waited 80 s for a free drone (logged as `bridge_none` seven times), was ordered at 16:50 and launched at 18:12. Every slot was held again after 272.6 s. On the second layout the same loss took 331.0 s for the same reason.
:::

## Slide 14 · (c)–(e) The disturbed flight as data {#s14}

<p class="slidehead"><b>14:05–15:00</b> (55 s) · criteria (c), (d), (e) · flight `fin_cdef_s1734`, mission log</p>
<figure class="slide"><img src="img/slides/s14.jpg" alt="Slide 14: disturbed flight timeline and table" loading="lazy"><figcaption>Slide 14. Line drones with a route (blue) and without (grey), minutes 8 to 29.5, with the five disturbances in amber.</figcaption></figure>

**On the slide.** Headline: losses detected within 1 s; connectivity restored in 82 s and 267 s. The chart and a table of the five disturbances: GCS radio off 90 s; line drone off (gimbal_11), 0.5 s, routed after 266.6 s, every slot held after 272.6 s; 20 % packet loss 150 s, reports 29/29, images 464/464; emergency region (−300, −300), spare dispatched once its route beats the line (203.5 s), first drone within 20 m after 298.1 s; gate relay off (gimbal_9), 0.2 s, routed after 82.2 s. [Numbers explained](numbers.html#n14).

::: say
The same flight as data from its log, so all five disturbances are visible at once; they are marked in amber along the top. Blue is line drones with a route to the GCS; grey is line drones on station without one. During the GCS outage there is no GCS to route to, so the whole line shows grey, but the line held its schedule. After each drone loss, the grey shrinks as the bridge arrives. Detection took 0.5 and 0.2 seconds, and the packet loss cost no report.
:::

::: cue
Point at the two brackets: restored in 267 s after the line drone, 82 s after the gate relay. If asked about the grey block at 10 min: the GCS radio was off, so no route to it can exist; the line kept its clock.
:::

::: take
All five disturbances in one mission, each detected, answered and recovered from, and the packet loss cost nothing.
:::

<figure class="fig"><img src="img/fig/disturbed_finCD.png" alt="Line drones with a route over the disturbed flight" loading="lazy"><figcaption>The chart on slide 14 at full size (from the deck's figure folder).</figcaption></figure>

### Likely questions {#s14-q}

::: qa "Detected within 1 s" — is that the time to notice silence? {#qp14-1}
No, and do not let it be read that way. It is the silence at the moment the drone was declared lost; the switch-offs were commanded through our panel, so the GCS knew at once. See [Q&A: detection](qa.html#q-detect).
:::

## Slide 15 · (f) Safety and geofence {#s15}

<p class="slidehead"><b>15:00–16:10</b> (70 s) · criterion (f) safety & collision avoidance, 10 % · all six flights</p>
<figure class="slide"><img src="img/slides/s15.jpg" alt="Slide 15: closest pair per flight" loading="lazy"><figcaption>Slide 15. Take-off excerpt from flight (a) at ×9.5 (00:00:16 → 00:04:55 in 29 s), and the closest airborne pair in each flight.</figcaption></figure>

**On the slide.** Bars: closest airborne pair per flight from the organisers' pose log: 25.05 (b) T_MAX 15; 24.99 (a); 24.97 (c)–(e) 2nd layout; 24.91 (b) R_COMM 50; 24.84 (c)–(e); 24.75 (a) 2nd layout; R_SAFE limit 20 m. Zeros: pose samples below R_SAFE, drones outside the geofence, flights with a sortie over T_MAX. Twin, same code: 75 flights over 15 cases, 0 hard-constraint events. [Numbers explained](numbers.html#n15).

::: say
Criterion (f), safety. The video is take-off in flight (a): drones leave the apron one vertical move at a time and fan out at 20 metres; returning drones fly 25 metres higher. On the right, every finale flight, measured on your own 10-hertz pose log, every airborne pair, every pose: the closest pair never went below 24.75 metres against 20. Not one pose sample below the limit, no drone outside the geofence, no sortie over the battery limit. In our twin, 75 more flights over 15 cases: zero hard-constraint events.
:::

::: cue
Excerpt 29 s at ×9.5. Talk over it from the start. If the close-up (`fin_f_closeup_s1702`) is in the deck instead: say it is a side camera over the apron on the same code, a video only, stopped at 900 s and not a scored flight; point at drones lifting off one at a time.
:::

::: take
Separation is by structure, so the margin barely moves: 24.75 to 25.05 m in every flight, against 20, measured on the organisers' own log.
:::

### Likely questions {#s15-q}

::: qa Why is the closest pair always about 25 m? {#qp15-1}
Because the plan keeps R_SAFE plus a 5 m buffer, 25 m, between every pair of slots and layers, and checks it before take-off. The closest pairs happen over the apron, where one drone is on the return layer and one is climbing: in flight (a) drones 1 and 13 at 542 s, about 45 m and 20 m up. The reactive filter's protection radius is also R_SAFE + 5 m.
:::

::: qa Have you ever broken separation in uavsim? {#qp15-2}
Yes, twice before the hand-in, both in the Stage 2 report: flight B (a runner fault on code `5439ba7`, 1.04 m, no contact; re-flown as B2 at 23.14 m) and Q4 (R_SAFE 15 m on older code `1547526`, 12.79 m between two returning drones at the apron entry; fixed and shown in the twin at 20.02 m, not re-flown in uavsim). Every finale flight on the submitted code: 0 samples below R_SAFE. See [Q&A](qa.html#q-rsafe15).
:::

::: qa How is "outside the geofence" checked? {#qp15-3}
Against the organisers' confirmed geofence (their e-mail of 30 November: the forest, the corridor and the GCS site), on every pose of the organisers' 10 Hz log, by `tools/uavsim_fence_check.py`. Zero drones outside, zero drone-seconds, in all six flights.
:::

## Slide 16 · All flights: the key metrics {#s16}

<p class="slidehead"><b>16:10–16:55</b> (45 s) · the guidelines' item 4 (key metrics per result)</p>
<figure class="slide"><img src="img/slides/s16.jpg" alt="Slide 16: all six flights against the key metrics" loading="lazy"><figcaption>Slide 16. Six uavsim flights on unmodified code, ten columns.</figcaption></figure>

**On the slide.** The six flights with sites found, within 10 s, mission time, packet loss, reports, search-line downtime, minimum separation, fence. Definitions under the table. [Numbers explained](numbers.html#n16).

::: say
Here is every finale flight against the five metrics you asked for, all on the same code. Zero seconds of search-line downtime whenever nothing failed, and after the worst failure every line drone routed again in 82 seconds. Find reports delivered: all of them in (a) and the disturbed flight, and all but one or two in the others, where the GCS still got every site it reported. Separation always above 24.7 metres, zero geofence violations.
:::

::: take
Six flights, one code: zero line downtime when nothing failed, every safety limit held, every reported site received.
:::

### Likely questions {#s16-q}

::: qa Six flights is not a statistic. How confident are you? {#qp16-1}
Agreed: one uavsim flight per case, because each 1 km flight takes about 10 hours to simulate. The spread comes from the twin, the same code with modelled aircraft: 80 flights (8 profiles × 10 seeds) for the Stage 2 report and 75 more (15 cases × 5 seeds) for the finale, none with a hard-constraint event. With 80 event-free flights, treating them as independent, the 95 % upper bound on the rate of a hard-constraint event is 3.7 % per flight. And the two simulators agree where compared: in the Stage 2 report, seven of eleven quantities compared on the same layout agree, with equal counts and event times within 5 s. See [Q&A: statistics](qa.html#q-stats).
:::

::: qa What does "packet loss" count? {#qp16-2}
All packets of every kind (telemetry, plans, coverage, reports, images) originated on our radio model, against those delivered; retries are inside a hop and not counted as losses. Most undelivered packets are telemetry and plans, which are superseded every second; reports and images are re-sent until acknowledged.
:::

## Slide 17 · Sim-to-hardware {#s17}

<p class="slidehead"><b>16:55–17:55</b> (60 s) · required by the guidelines (item 5)</p>
<figure class="slide"><img src="img/slides/s17.jpg" alt="Slide 17: hardware transition" loading="lazy"><figcaption>Slide 17. What changes part by part, and the test ladder 0–5.</figcaption></figure>

**On the slide.** Table: flight control (ArduPilot SITL, MAVLink GUIDED → ArduPilot on a Pixhawk-class controller over serial; bench test props off); camera (Gazebo frames over ROS 2 → RGB camera over ROS 2; check ArUco reads on printed plates); radio (our model capped at 100 m → a mesh radio; measure range and set R_COMM from it); compute (one agent per drone → a companion computer per drone, Raspberry Pi 5 or Jetson-class; check frame rate); ground (GCS planner and console → same software on a laptop). Ladder: 0 SITL done; 1 bench; 2 measure the radio; 3 one drone, tethered then free, safety pilot; 4 two or three drones, wide R_SAFE, one rotation; 5 full conveyor with spares, line of sight. BVLOS only with DGCA authorisation.

::: say
How this moves to real drones. The autonomy already talks to real interfaces: MAVLink to ArduPilot, the same firmware family we flew in SITL, and camera frames over ROS 2. Each drone's agent would run on a companion computer wired to a Pixhawk-class controller; the GCS planner runs on the ground laptop; and a real mesh radio replaces our radio model, so measuring that radio is the first job. Then the ladder: bench test, radio measurement, one drone, two or three with wide separation, then the full conveyor, all within line of sight. BVLOS only with DGCA authorisation.
:::

::: take
Only the backend changes; the autonomy already speaks the real interfaces. The first job is to measure the radio we modelled.
:::

### Likely questions {#s17-q}

::: qa What breaks first on real hardware? {#qp17-1}
Most likely the radio: real links are not discs, they fade with terrain, antennas and interference, and a mesh radio's throughput and latency differ from our 2 Mbit/s model. That is why step 2 measures it and sets R_COMM and the link parameters from the measurement. Next: GPS and wind error against 25 m spacing (the safety margin absorbs metres, not tens of metres), and the detector on real plates in real light. See [System: hardware path](system.html#hardware).
:::

::: qa What does DGCA require for BVLOS? {#qp17-2}
Say only what is certain: in India, beyond-visual-line-of-sight operation needs specific authorisation from the DGCA, so every step of our ladder is within line of sight until that is granted. Do not quote rule numbers from memory. See [Q&A: regulation](qa.html#q-dgca).
:::

## Slide 18 · Limits {#s18}

<p class="slidehead"><b>17:55–18:45</b> (50 s) · honesty; supports every criterion</p>
<figure class="slide"><img src="img/slides/s18.jpg" alt="Slide 18: known limitations" loading="lazy"><figcaption>Slide 18. Across all six flights: 55 of 60 sites, 47 of 55 within 10 s, 0 safety limits crossed; five limitations with frequency, cause and proposed mitigation.</figcaption></figure>

**On the slide.** Top strip: 55 of 60 sites found; 47 of 55 finds at the GCS within 10 s; 0 safety limits crossed. Table: site appears just behind the sweep (2 of 60, the same site in 2 flights); reduced coverage at half radio range (2 of 60, both at R_COMM 50); delayed delivery (8 of 55 finds, 86–579 s after detection); isolated false detection (1 in 6 flights); slow line recovery (82.2 s at the gate, 266.6 s mid-line). Mitigations are proposed, not in the code. [Full chapter](limits.html).

::: say
What still goes wrong, with how often, across all six flights. We found 55 of 60 sites. Two misses are the same site on the judged layout: it appears in a corner the line has just swept. Two are at half the radio range, where the shorter line covers half the forest. The fifth came after our one false report: the decoder read a six-pixel speck as marker 7, and the ground station then dropped the real one as a duplicate. We know that fix, but today we show only the submitted code. Eight finds arrived late: spares found them outside radio range and carried the image home, so nothing was lost, but it took minutes. And refilling the line after a loss takes 82 seconds at the gate and 267 mid-line. The right-hand column gives the proposed mitigation for each; none of it is in the code you have seen.
:::

::: cue
Read the top strip first, then go row by row; don't read the Why column aloud word for word.
:::

::: take
We know exactly how often each failure happens and why, and none of it is a safety failure.
:::

### Likely questions {#s18-q}

::: qa If you know the false-report fix, why not show it? {#qp18-1}
Because the guidelines judge the submitted code and say results that cannot be reproduced will not be scored. Every number in the talk is reproducible from `c68721a`. The fix (reject decodes smaller than the smallest real marker seen: real decodes were 9.3–23.8 px, the false one 6.1 px) is identified, not flown.
:::

## Slide 19 · Summary {#s19}

<p class="slidehead"><b>18:45–19:25</b> (40 s) · one number per criterion · leave it up for the Q&A</p>
<figure class="slide"><img src="img/slides/s19.jpg" alt="Slide 19: results against each criterion" loading="lazy"><figcaption>Slide 19. Six tiles in weight order.</figcaption></figure>

**On the slide.** Mission completion 25 %: 9 of 10 in the Stage 2 scenario, all 9 within 10 s; 10 of 10 in 2 other flights. Communication 25 %: 29 of 29 reports through 20 % loss and a 90 s GCS outage. Relay & roles 20 %: 32 hand-overs, 31 on the clock, 1 re-assigned after a loss. Fault recovery 15 %: 82.2 s, gate relay lost, detected in 0.2 s, whole line routed again; 266.6 s after a mid-line loss. Safety 10 %: 0 breaches of R_SAFE, geofence or T_MAX in 6 flights; closest pair 24.75 m. Innovation 5 %: 0 s search-line downtime in all 4 flights without a failure.

::: say
To sum up against your six criteria, one number each. Mission completion: in the Stage 2 scenario 9 of 10 sites, every one at the ground station within 10 seconds; with a shorter battery, and on the second layout under disturbance, all 10. Communication: 29 of 29 reports delivered through 20 per cent packet loss and a 90-second ground-station outage. Relays and roles: 32 hand-overs in one mission, 31 on the shared clock and one re-assigned after a loss. Fault recovery: the gate relay lost, detected in 0.2 seconds and the whole line routed again in 82; after a mid-line loss it took 267. Safety: across six flights, not one breach of R_SAFE, the geofence or the battery limit, measured on your own pose log; the closest pair was 24.75 metres against 20. And the innovation, one formation that does all of it: because every drone that searches is also a relay, the search line had zero seconds of comms downtime in all four flights without a failure. Every number comes from a log on this laptop. Thank you; we would love your questions.
:::

::: cue
Leave this slide up for the whole Q&A. Point at a tile when a question touches its criterion.
:::

::: take
One number per criterion, every one from a log on this laptop.
:::

## Backup 20 · Reproduce {#s20}

<p class="slidehead"><b>Open only when asked</b> to show logs or re-run</p>
<figure class="slide"><img src="img/slides/s20.jpg" alt="Backup slide 20: flights, archives and commands" loading="lazy"><figcaption>Slide 20. Each flight's archive, SHA-256 prefix, parameters and layout seed; the commands that recompute every number.</figcaption></figure>

**On the slide.** (a) `fin_a_b100`, `hackatoons_20261209T220106Z.tar.gz`, `3771a646…`, judged, seed 1734979148. (c)–(e) `fin_cdef_s1734`, `hackatoons_20261211T143056Z.tar.gz`, `d80352c1…`, judged + `inject_q3r_ab`, 1734979148. (b) `fin_b_tm15_s1734`, `hackatoons_20261212T032256Z.tar.gz`, `271517e6…`, T_MAX 15. (b) `fin_b_r50_s1734`, `hackatoons_20261212T165457Z.tar.gz`, `ac233d63…`, R_COMM 50. 2nd layout `fin_cdef_s1702`, `hackatoons_20261211T000804Z.tar.gz`, `9b65da63…`, seed 1702828741. Limits `fin_a_s1702`, `hackatoons_20261210T125104Z.tar.gz`, `1281f827…`, seed 1702828741. Commands: `python tools/uavsim_bag_check.py <archive.tar.gz> --r-safe 20 --t-max-s 1200`; `python docs/report/flight_metrics.py`.

::: note Notes
Q&A: open this if asked to show logs or re-run. Run the bag check on the named archive; for a live run, the twin takes minutes and a 300 s uavsim flight takes about 65 min of compute.
:::

::: qa Can you re-run it now? {#qp20-1}
Yes, two ways. The twin re-flies the same scenario in minutes on this laptop, with the same GCS, agent, planner and radio code. A uavsim flight is slower than real time on our hardware: a 300 s flight takes about 65 minutes of compute, a full 1 km mission about 10 hours. Re-checking the safety numbers from the organisers' own pose log takes a minute with the bag check. See [Q&A: reproduce](qa.html#q-reproduce).
:::

## Backup 21 · Line design {#s21}

<p class="slidehead"><b>Open only when asked</b>: "what changed when you changed the .yaml?"</p>
<figure class="slide"><img src="img/slides/s21.jpg" alt="Backup slide 21: line designer output" loading="lazy"><figcaption>Slide 21. The designer's output at three settings, read from each flight's own schedule.</figcaption></figure>

| Setting | Slots | Spacing | Step | Drones in rotation | Forest under the line |
|---|---|---|---|---|---|
| Judged (R_COMM 100, T_MAX 20) | 11 | 95.0 m | 90.8 s | 14 | 69 % |
| T_MAX 15 min | 9 | 90.0 m | 80.0 s | 13 | 51 % |
| R_COMM 50 m | 14 | 47.5 m | 74.0 s | 18 | 50 % |

Search height 20 m, return height 45 m, landing budget 36.5 s and battery swap 90 s in every case. If no safe line exists at a given R_COMM, the designer flies the nearest feasible range or refuses to start and says why.

::: note Notes
The designer chose all of this from the live parameters; nothing was retuned. (The judged step is 90.85 s; the table rounds it to 90.8.)
:::

## Backup 22 · Whole-mission videos {#s22}

<p class="slidehead"><b>Open only when asked</b>: "can we see the whole flight?"</p>
<figure class="slide"><img src="img/slides/s22.jpg" alt="Backup slide 22: whole-mission videos on both layouts" loading="lazy"><figcaption>Slide 22. Left: the disturbed flight (×20.4, 140 s). Right: the same five disturbances on the second layout (×71.7, 40 s).</figcaption></figure>

(c)–(e): 9 of 10 sites, routes back in 82.2 s and 266.6 s. Second layout: 10 of 10 sites, routes back in 82.1 s and 331.0 s.

::: note Notes
Whole-mission recordings, same rules: every Nth frame kept, no cuts, sim clock bottom-right. Left the disturbed flight (c)–(e); right the same five disturbances on the second layout.
:::

## Backup 23 · (a) site by site {#s23}

<p class="slidehead"><b>Open only when asked</b>: "how fast after a site appears do you find it?"</p>
<figure class="slide"><img src="img/slides/s23.jpg" alt="Backup slide 23: flight (a) site by site" loading="lazy"><figcaption>Slide 23. Appearance, detection and image delivery per site in flight (a).</figcaption></figure>

| Marker | Appeared (mission s) | Found (mission s) | Image at GCS after |
|---|---|---|---|
| 4 | 0.0 | 310.5 | 0.26 s |
| 0 | 460.7 | 608.2 | 0.44 s |
| 8 | 424.4 | 885.9 | 0.47 s |
| 1 | 914.5 | 1100.0 | 0.41 s |
| 9 | 1234.7 | 1610.2 | 0.43 s |
| 6 | 1509.0 | 1614.1 | 0.59 s |
| 3 | 1800.0 | 1935.5 | 0.29 s |
| 7 | 1383.1 | 2001.6 | 0.66 s |
| 5 | 1719.3 | 2140.1 | 0.27 s |

Marker 2, the one miss, appeared at 1771.8 s in the south-west corner, just after the line had swept past. Mean appear-to-find time 306.7 s (`flights.json`, `finA`, `spawn_to_detect_mean_s`).
