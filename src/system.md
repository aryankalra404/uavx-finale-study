# 4. System deep dive

<p class="lead">How C-DAWN works, part by part, read from the submitted code (<code>c68721a</code>; the <code>cdawn/</code> tree is identical at the repository's head). Each section gives the idea in plain words, then the mechanism, then the file to open if a judge asks to see it. Section numbers match nothing on the slides: use the sidebar or the list on the right.</p>

::: note In plain words
C-DAWN is planned on the ground and flown on a clock. Before take-off the ground station designs one straight line of drone positions and gives every drone a timetable. In flight each drone works out where it must be from GPS time alone, so the line keeps turning even if messages stop. The ground station steps in only when something changes: a drone is lost, a region becomes urgent, or a parameter is edited.
:::

## Architecture and the truth boundary {#architecture}

<figure class="fig"><img src="img/architecture.png" alt="C-DAWN architecture" loading="lazy"><figcaption>The team's architecture figure, from the Stage 2 evidence. Everything inside the blue line sees only its own camera, telemetry, the radio and the manifest.</figcaption></figure>

<figure class="fig"><img src="img/slides/s05.jpg" alt="Architecture slide" loading="lazy"><figcaption>Slide 5: what runs where.</figcaption></figure>

Three kinds of process:

1. **The GCS** (`cdawn/autonomy/gcs.py` and the planners it calls). At start it reads the organisers' manifest and `params.yaml`, designs the line, checks it, and sends every drone its roster. In flight it listens, judges losses, assigns bridges and emergencies, and writes the mission log. It re-reads `params.yaml` while flying.
2. **The radio network** (`cdawn/comms/`). Every packet between any two of our processes goes through it. There is no other channel, so communication results measure this model and nothing else.
3. **24 UAV agents** (`cdawn/autonomy/agent.py`), identical code. Each computes its own clock slot, detects ArUco markers in its own camera frames, reports, and passes every setpoint through the safety filter.

Underneath, a **backend** connects an agent to an aircraft: `cdawn/backends/uavsim/` talks MAVLink to ArduPilot SITL in GUIDED mode and reads camera frames from ROS 2; the twin backend flies the same agents on kinematic models.

**The truth boundary.** An agent knows only its own camera, its own telemetry, what the radio delivers and the manifest. A test audit fails if anything under `cdawn/autonomy`, `cdawn/comms` or `cdawn/backends` imports twin ground truth or reads the organisers' ground-truth files, world, scene or pose topics. A second audit fails if a world value (forest size, GCS position, pad positions, parameter values) is typed into the code instead of read at run time. 817 tests passed at hand-in.

::: qa Is this centralised or decentralised? {#qs-central}
Planned centrally, flown independently. The GCS designs the line and the roster before take-off; in flight each drone computes where it must be from GPS time and its roster entry, so the rotation needs no message. The GCS is needed only to change the plan: losses, bridges, emergencies, parameter changes.
:::

## The line designer {#designer}

<figure class="fig"><img src="img/fig/line_plan.png" alt="Line plan for flight (a)" loading="lazy"><figcaption>The line plan for flight (a), drawn to scale from the designer's output.</figcaption></figure>

**Idea.** Put the drones on one straight line from a gate beside the GCS, spaced just under radio range, and turn the line about the gate like a clock hand. Every drone on the line is then both a searcher and a relay.

**Mechanism** (`cdawn/autonomy/formation.py`, `pivot.py`):

- **Pivot and slots.** Slot 1 (the gate) sits beside the GCS. Slot i lies at (i − 1) × spacing along the line's current heading. The line sweeps the forest by turning about the gate.
- **Shortening near the edge.** When the tip would leave the forest, every slot is scaled about the pivot by the same factor (a homothety), so neighbours stay at the same fraction of their spacing and no pair closes in.
- **Spacing.** It starts at `relay_spacing_fraction` 0.80 × R_COMM. If no line passes every check there, it tries the fallbacks 0.85, 0.90 and 0.95 and keeps the one that flies with the widest covered share. At the judged settings that was 0.95 (95 m); at T_MAX 15 it was 0.90 (90 m); at R_COMM 50 it was 0.95 (47.5 m).
- **Checks before take-off.** Separation between all slots at rest and during every slide; every hop within R_COMM; pads and the apron; the geofence with margins; slot speeds; battery on every sortie. If no line passes at the live R_COMM, the designer tries R_COMM + 5 m steps up to the 100 m ceiling (the nearest feasible range), or refuses to start and says why.
- **Outputs**, for flight (a) in `schedule.txt`: `n_slots` 11, spacing 95 m, `period` 90.85 s, `fill_period` 22.03 s, `takeoff_s` 26.25, `fleet_needed` 14, `covered_fraction` 0.6869, `search_agl` 20, `return_agl` 45.

::: take
Nothing about the line is hand-tuned: change the .yaml and the designer re-sizes it. That is how flight (b) ran unmodified code.
:::

## Clock-slot rotation {#rotation}

<a class="watch" href="course.html#conveyor"><b>Watch</b> The conveyor animation: the line turning and stepping, drawn from the code's rules (opens the original course).</a>

<figure class="fig"><img src="img/q3h_line.png" alt="Line positions at four moments of flight q3h" loading="lazy"><figcaption>The line's real positions at four moments of uavsim flight q3h, from its own log. Stage 2 evidence (2 December), before the finale flights.</figcaption></figure>

<figure class="fig"><img src="img/fig/rotation_schematic.png" alt="Rotation schematic" loading="lazy"><figcaption>One conveyor step: a fresh drone enters the gate, every drone moves out a slot, the tip drone climbs and goes home.</figcaption></figure>

**Idea.** The mission (about 47 min) is longer than a battery (20 min), so the line is a conveyor belt: a fresh drone enters at the gate, everyone moves out one slot, and the drone at the tip, which has been airborne longest, goes home to swap its battery.

**Mechanism** (`cdawn/autonomy/conveyor.py`):

- **The clock.** Step j happens at `Clock.step_time(j)`. The first `n_slots` steps (filling the line) are one fill period apart; then one rotation period apart. Both depend only on the live parameters and the manifest, so every drone computes the same times.
- **The roster.** Step j belongs to `Roster.owner(j)`: the manifest's vehicles in sysid order, round robin over the first `fleet_needed`. Every drone computes the same owner without a message, so two drones can never launch on the same step even if neither hears anything.
- **Where a drone is.** From its entry step e alone: take-off before step e; entry into slot 1; on station, slot (j − e) → (j − e + 1) at each step j; at step e + n_slots it climbs straight up to the return layer, flies home on it, waits over its pad until its landing slot, descends, and is ready again `landing_budget_s + battery_swap_s` after the descent began.
- **Not ready on its turn** (charging, lost, stopped): it does not launch, the slot stays empty, and the hole rides outward and leaves at the tip.
- **Rules.** (1) The schedule needs no message. (2) A message may always make a drone hold. (3) Nothing moves a drone off its schedule except the safety layer.

Of the 24 drones, 14 (`fleet_needed`) rotate through the line; the other 10 are spares for outer search, bridges and emergencies.

## The hand-over period {#period}

**In one sentence:** the usable battery, divided by the number of slots, never shorter than one landing plus one take-off on the apron.

From `formation._period` and `_sizing`:

- budget = T_MAX − take-off time − landing budget (36.5 s) − landing reserve (20 s).
- A drone spends `n_slots` periods on station, then flies home (`t_home`) and lands.
- With no waiting, the longest period is (budget − t_home) / n_slots.
- Floors: never below `p_min` = landing + take-off (the apron works one vertical move at a time), and never below the time one step takes.
- Alternative: if a landing would collide with the next take-off, the drone waits for the n-th step after leaving; then the period is budget / (n_slots + n), and the first n late enough that also keeps the apron clear is taken.
- An apron rule: the next leaver must not reach the apron before this lander is one separation below the return layer.
- The designer takes the longest period that satisfies all of these.

Results: **90.85 s** (judged), **80.0 s** (T_MAX 15, with 9 slots), **74.0 s** (R_COMM 50, with 14 slots). Because each drone's sortie is n_slots periods plus its trips, it fits inside T_MAX by construction: the longest sortie in flight (a) was 1161.5 s of 1200; at T_MAX 15, 861.5 s of 900.

::: qa Why is the T_MAX 15 period shorter, not longer? {#qs-period}
Less battery means fewer periods fit. The designer cut the line to 9 slots (less battery to spend on station) and the period to 80 s; the line covers 51 % of the forest instead of 69 %.
:::

## The radio model {#radio}

uavsim has no radio, so ours stands in (`cdawn/comms/link.py`, `network.py`). The values are assumptions, stated on slide 3.

- **Link exists** only if distance d ≤ R_COMM (read live, capped at `r_comm_ceiling_m` 100 m).
- **SNR(d)** = SNR_edge + 10 · n · log10(R_COMM / d), with SNR_edge = 10 dB and path-loss exponent n = 2.2.
- **Bit error rate** (BPSK) = 0.5 · erfc(√SNR), combined independently with the evaluators' operator BER.
- **Packet error rate** = 1 − (1 − BER)^(8L) for L bytes; the evaluators' packet-loss setting is applied on top.
- **Timing:** 2 Mbit/s, 2 ms processing per hop, 12 B header.
- **Retries:** up to 4 retries per hop (5 attempts).
- **Packets:** report 40 B; image 16,384 B sent as 16 fragments of 1 kB; time-to-live 300 s.
- **Adaptation:** each radio estimates a link's BER from its own acknowledged and failed attempts, picks the fragment size for best throughput, and repeats a report until per-hop delivery reaches 0.997 (at most 64 attempts).
- **Priorities:** report > image > plan > candidate > telemetry > coverage.

::: qa Why 100 m? {#qs-100}
It is the organisers' R_COMM, the range at which their problem says two drones can talk. Our model treats it as a hard edge and adds bit errors inside it; the cap stops a changed .yaml from giving us a longer radio than the stated maximum.
:::

## ETX routing {#etx}

**Idea.** Prefer the route that needs the fewest transmissions in expectation, not the fewest hops.

- Link weight: ETX = 1 / (1 − PER), using the packet error rate of a reference packet.
- The GCS-rooted shortest path (Dijkstra) is recomputed every tick from the links that exist.
- Two good hops (ETX ≈ 1 each) beat one marginal hop (ETX 3 or more).
- Origin: De Couto et al., MobiCom 2003 ([Literature review](prior-art.html#etx)).

## Store-and-forward {#store-forward}

<a class="watch" href="course.html#mesh"><b>Watch</b> The mesh animation: a find hopping home, and a find waiting on board until a drone comes back into range (opens the original course).</a>

**Idea.** If there is no route, keep the packet and carry it; deliver when a route appears.

- A packet that runs out of retries stays at the furthest node it reached and is retried from there.
- A drone with no route at all keeps its reports queued (it is a data mule) and flies them home or back into range.
- **Agent reporting** (`agent.py`): a find is not done until a GCS plan lists the marker with its image complete. Until then the drone re-sends it every `plan_refresh_s` (10 s) while a route exists. That is why flight (a) shows 30 report packets for 9 sites.
- Cost: finds made out of range arrive late. That is 8 of 55 finds, 86–579 s late (see [Limitations](limits.html#late)).

## Loss detection {#loss}

<a class="watch" href="course.html#switch-off"><b>Watch</b> The switch-off animation: what the swarm does, stage by stage, when a drone is switched off (opens the original course).</a>

<figure class="fig"><img src="img/q3h_links.png" alt="Disturbances, contact and waiting messages in flight q3h" loading="lazy"><figcaption>uavsim flight q3h: each disturbance marked, the share of drones in contact, and messages waiting to be delivered. Stage 2 evidence (2 December), before the finale flights.</figcaption></figure>

Two paths in `gcs.py`:

1. **Switched off by our panel or inject file.** `switch_off()` is called and the GCS declares the drone lost at once (reason `switched_off`). The 0.2 s and 0.5 s on the slides are the drone's silence at that moment.
2. **Silent failure** (a dead radio, a crash). `_chain_says_lost`: the GCS counts silence as evidence only where a route to the drone should exist, that is, when chain neighbours report that they do not hear it although its last position is within their reach. Timeout `heartbeat_timeout_s` 5 s, raised automatically when measured telemetry delivery is poor. The inject module's `radio {name, on}` command creates exactly this case.

During its own outage the GCS does not count the silence against any drone.

::: warn Be precise
If a judge asks "how do you detect a failure in 0.2 s?", the answer is path 1. Say that an unannounced failure takes at least the 5 s heartbeat timeout, and that the recovery afterwards is the same.
:::

## Bridges and spares {#bridges}

When a line drone is lost (`bridge.py`):

1. Its future launch turns pass at once to a spare (one "hand-over after a loss" on slide 12).
2. A spare is ordered to fly the lost drone's scheduled point as a **bridge**, at least one separation above the search layer (cruising two separations up), so it never shares a layer with the line. The order goes `bridge_wait_s` (10 s) after silence; for a switch-off, as soon as a spare is free.
3. The bridge rides the hole outward with the conveyor and leaves when the hole reaches the last slot.
4. **No spare free:** the line holds one step and shortens from the far end (logged as `bridge_none`, retried). In flight (c)–(e) that lasted 80 s after the mid-line loss.

## The safety filter {#safety}

Every setpoint passes through `SafetyLayer.filter` (`cdawn/autonomy/safety.py`). The backend accepts only a `SafeSetpoint`, and that type can be built only by the filter (a private token); a test proves a bypass raises.

- **Separation:** sep = R_SAFE + 5 m buffer = 25 m.
- **Conflict test:** a neighbour is inside sep now, or the closest point of approach falls inside sep within `cpa_horizon_s` 6 s.
- **Avoidance:** sampled reciprocal velocity obstacles (van den Berg et al.). Candidates: 16 headings × 4 speeds plus climb, hold and descent rates. Cost = deviation from the wanted velocity + conflict penalty + a right-of-way bias 0.25. Each drone takes half the avoidance; a landing drone takes none.
- **Geofence:** the stopping point (and the path to it) is kept 1 m inside the fence.
- **RTL is refused** in the uavsim backend (`link.py`, `FORBIDDEN_MODE_IDS`): in uavsim "home" is the forest centre, so RTL would fly into the forest across the layers.

::: note A wording trap
The Stage 2 report says the filter "separates them vertically". The code picks a 3-D velocity from a sampled set, which may climb, hold or descend. Describe it as the code does.
:::

In flight (a) the filter acted on 251 occasions (`safety_interventions_acting`), most of them over the apron. The closest pair was still 24.99 m.

## Altitude layers {#layers}

- **Search and outbound:** 20 m above ground.
- **Return:** 25 m higher (45 m), so a drone flying home never crosses the line's layer.
- **Outer search (spares):** above both.
- **Apron:** one vertical movement at a time; pads 6 m apart. The organisers count a drone as airborne above 1 m, so two simultaneous lifts from neighbouring pads would breach R_SAFE; the schedule never does that unless the designer proves the lander's pad stays clear of the departure track.

## Geofence {#geofence}

From the organisers' e-mail of 30 November, an L shape:

- forest: x, y ∈ [−500, 500] m;
- corridor: x ∈ [−600, −500];
- apron: x ∈ [−630, −600], y ∈ [−21, 21].

Planned points keep `geofence_margin_m` 2 m inside; the safety filter keeps the stopping point 1 m inside. Checked after each flight on the organisers' pose log by `tools/uavsim_fence_check.py`: 0 drones outside in all six flights.

## Emergency dispatch {#emergency}

When the operator marks an emergency region (`residual.Planner.mark`):

1. The GCS raises the search belief there.
2. If the line can turn to it early and safely, it does.
3. Otherwise it sends a spare **only when the spare's checked route** (separation, battery, landing place, geofence) **arrives before the line would**.

In flight (c)–(e): the line was due in 350.5 s; turning early was not safe; the first spare route that beat the line was found 203.5 s after the mark; gimbal_17 launched, came within 20 m at 298.1 s and was overhead at 333.6 s.

::: qa Could it be faster? {#qs-emerg}
Yes, by holding one spare airborne near the gate, ready to go. That trades battery and apron time for response time; the submitted code does not do it. We kept the rule that a dispatch never crosses a hard limit.
:::

## Live parameter changes {#params-live}

The GCS re-reads `params.yaml` while flying. A new R_COMM, R_SAFE or T_MAX re-runs the same designer; a live T_MAX change rescales every battery's capacity at once.

Evidence (uavsim, before the hand-in, Stage 2 report): in flight Q2, T_MAX was cut from 20 to 10 minutes at 300 s. The line unwound, a shorter-period line took its place at 832.5 s (the twin predicted 837.0 s), the longest sortie was 561.7 s against the new 600 s, and the closest pair 25.00 m. Live T_MAX changes were flown in Q2 and Q5. The finale flights (b) changed the .yaml before the start.

## Sim-to-hardware {#hardware}

Only the backend changes; the autonomy already speaks MAVLink and ROS 2. Full chapter: [From simulation to hardware](hardware.html).

## Twin and uavsim {#twin}

| | Twin | uavsim |
|---|---|---|
| Aircraft | kinematic models | ArduPilot SITL (Copter 4.7.1), Gazebo Harmonic |
| Camera | modelled detection | rendered frames over ROS 2, OpenCV ArUco |
| Same code | GCS, agent, planner, radio | GCS, agent, planner, radio |
| Wall time | median 457 s per flight | about 10 h per 1 km flight |
| Used for | many seeds, statistics, screening | proof of what depends on the aircraft: separation, flight times, landing, detection |

In the Stage 2 report, 7 of 11 quantities compared on the same layout agree between the two (equal counts, event times within 5 s).
