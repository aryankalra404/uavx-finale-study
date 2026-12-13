# 2. Every number explained

<p class="lead">Every figure on every slide: what it means, how it was measured, which flight and file it comes from, and which of the organisers' criteria it serves. Unless a line says <b>twin</b>, a number is from <b>uavsim</b> (the organisers' simulator: ArduPilot SITL + Gazebo) running the submitted code <code>c68721a</code>.</p>

::: note In plain words
Every number on the slides comes from a logged flight. Most are from uavsim, the organisers' simulator, flown on the submitted code; the few from our twin are always marked. This chapter says what each number measures and where it comes from, so that no follow-up about a number can surprise you. Learn the five metric definitions first; they answer half the questions.
:::

::: note Where the numbers live
- **Flight table:** `docs/report/tables/flights.json` in the code repository (rows `finA`, `finA2`, `finCD`, `finCD2`, `finB15`, `finB50`), computed by `docs/report/flight_metrics.py` from each flight's events and the organisers' archive.
- **Line checks:** the deck's `build/numbers.json` (route of every line drone at every state message, about one a second).
- **Per-flight write-ups:** `eval_results/uavsim_fin_*/README.md`, one per flight, with the disturbance times and the reasons for every miss.
- **Safety numbers:** `tools/uavsim_bag_check.py <archive> --r-safe 20 --t-max-s 1200` on the organisers' own 10 Hz pose log, and `tools/uavsim_fence_check.py` for the geofence.
:::

## The five key metrics: definitions {#defs}

The guidelines ask for these five on every result. Say the definition before the number if asked.

| Metric | Our definition | Source field | Criterion |
|---|---|---|---|
| Mission completion time | From mission start to the end of the run, when every drone is down: (last state message − t0) / 60 | `mission_min` | (a), (b) mission completion 25 % |
| Packet loss | 1 − (packets delivered / packets originated), over **all** packet classes on our radio model (telemetry, plan, coverage, report, image, candidate) | `1 − pdr_all` | (c) communication 25 % |
| Communication downtime | Search-line downtime: total time any line drone on station had no route to the GCS, checked at every state message (median spacing 1.07 s) | `line_gap_s` in `numbers.json` | (c) communication 25 % |
| Minimum separation | Closest pair of airborne drones (above 1 m) on any pose sample of the organisers' 10 Hz pose log | bag check (closest pair) | (f) safety 10 % |
| Geofence violations | Drones (and drone-seconds) outside the organisers' confirmed geofence on the same pose log | fence check | (f) safety 10 % |

Two more columns appear on slide 16:

- **Sites found.** Correct reports at the GCS against the organisers' `ground_truth.json`; a false report does not count as found.
- **Within 10 s.** Finds whose report *and complete image* reached the GCS within 10 s of detection (the organisers' rule, QA 29 Oct, Q23–Q24). `in_deadline` in `flights.json`.

### Search-line downtime against connectivity {#n-downtime}

Two different measures, and a professor may set them against each other.

- **Search-line downtime: 0 s** in every flight without a failure (flight (a): 23,491 line positions checked, every one with a route). The line is built so that it is always linked.
- **All-airborne connectivity: 80.9 %** in flight (a) (`connectivity` 0.8093). This counts *every* airborne drone, including spares sent out of range on purpose to search the 31 % of the forest the line never covers, and drones flying home. Those are designed to carry finds home (store-and-forward), not to stay linked.
- `downtime_s` (7645.9 s in flight (a)) in `flights.json` is the sum of out-of-route time over all drones, which is why it is large; it is not on the slides.

::: take
"Zero seconds" is about the line, the relay chain the design promises. Never call it "zero downtime" for the whole fleet.
:::

### Packet loss, worked {#n-loss}

Flight (a): 81,850 packets originated, 79,256 delivered, so PDR 0.9683 and packet loss 3.2 %. Most undelivered packets are telemetry (62,592 originated, PDR 0.962) and plans (6,620, PDR 0.963); both are superseded by the next one, so a lost one costs nothing. Report packets: 30 of 30 delivered; image fragments 480 of 480.

Retries inside a hop are not losses: a packet counts as lost only when it is dropped, for example when it waits in a store-and-forward queue longer than its 300 s time-to-live.

## Slide 2: the problem {#n2}

| Number | Meaning | Source |
|---|---|---|
| 1 km² forest | Forest x, y ∈ [−500, 500] m | organisers' manifest; scenario `forest_1km.yaml` |
| 10 sites over 30 min | Sites appear at random times in the first 30 min | problem statement; `ground_truth.json` |
| 24 Iris | ArduPilot Iris quadcopters with a gimbal camera | manifest |
| R_COMM 100 m | Radio range parameter, read live | `params.yaml` |
| about 12 hops | GCS at x = −615 m; far corners about 1.22 km away; 1.22 km / 100 m | geometry |
| T_MAX 20 min | Battery endurance per sortie | `params.yaml` |
| R_SAFE 20 m | Minimum separation between airborne drones | `params.yaml` |
| 10 s | Detection to report *with image* at the GCS | QA 29 Oct, Q23–Q24 |
| 25 / 25 / 20 / 15 / 10 / 5 % | The organisers' evaluation weights | problem statement |

## Slide 3: assumptions {#n3}

| Number | Meaning | Where it is set |
|---|---|---|
| 100 m cap | Our radio reads R_COMM live but never exceeds `r_comm_ceiling_m` 100 m | scenario file |
| Path-loss exponent 2.2 | Log-distance path loss; 2 is free space | `cdawn/comms/link.py` parameters |
| 10 dB at the edge | SNR at d = R_COMM | same |
| BPSK | Bit error rate 0.5·erfc(√SNR) | same |
| 2 Mbit/s | Link rate | same |
| 4 retries per hop | 5 attempts in all | same |
| 40 B report, 16 kB image | The image goes as 16 fragments of 1 kB | same |
| 90 s swap | Battery swap time on the pad, an assumption | scenario file |
| about once a second | State messages, median 1.07 s apart in flight (a) | `numbers.json` |
| 20 m | Search height (camera footprint reaches 31.1 m either side) | scenario; `fin_b_r50` README |

::: note Why 10.5 dB at 95 m
SNR(d) = 10 dB + 10 × 2.2 × log10(R_COMM / d). At d = 95 m and R_COMM = 100 m that is 10 + 22 × 0.0223 = 10.49 dB. With BPSK the bit error rate there is about 10⁻⁶, so a 40 B report almost always crosses in one try.
:::

## Slide 6: the line {#n6}

| Number | Meaning | Source |
|---|---|---|
| 11 slots | Positions in the line, slot 1 is the gate beside the GCS | flight (a) `schedule.txt` (`n_slots 11`) |
| 95 m apart | `relay_spacing_fraction` 0.95 × R_COMM: the designer started at 0.80 and took the fallback that flies with the widest covered share | `schedule.txt`; scenario `relay_spacing_fallback` |
| 69 % | Share of the forest the line passes over during its sweep (`covered_fraction` 0.6869) | `schedule.txt` |

Criterion: relay & role management (20 %) and communication (25 %): spacing below R_COMM is what makes every searcher a relay.

## Slide 7: the rotation {#n7}

| Number | Meaning | Source |
|---|---|---|
| 09:58, 10:14, 11:38 | Sim-clock times of one real hand-over in flight (a): before, during, after | flight (a) event log; `rotation_facts.json` |
| drones 13, 0, 3, 1 | Gate before; fresh drone entering; tip drone leaving; next on the pad | same |
| 14 of 24 | `fleet_needed`: drones in the round-robin roster; the other 10 are spares | `schedule.txt` |
| 90.85 s | Hand-over period at judged settings | `schedule.txt` (`period`) |
| 80.0 s | Period at T_MAX 15 min | `fin_b_tm15_s1734` schedule |
| 74.0 s | Period at R_COMM 50 m | `fin_b_r50_s1734` schedule |
| 45 m | Return layer: search 20 m + 25 m | `schedule.txt` (`return_agl`) |

How the period is computed: [System: the period](system.html#period).

## Slide 8: the innovation strip (twin) {#n8}

| Number | Meaning | Source |
|---|---|---|
| 0.2 → 7.4 of 10 | **Twin**, seeds 1–5: reports at the GCS within 10 s, earlier separate-roles design against C-DAWN | Stage 2 report, design comparison |
| 4.2 → 0 per flight | **Twin**, same seeds: separation breaches per flight | same |

Also in that comparison (twin): sites found 7.2 → 10.0, connectivity 41.6 → 78.4 %. These are twin numbers; say "in our twin" when you say them.

## Slide 9: (a) Stage 2 scenario {#n9}

Flight `fin_a_b100`, archive `hackatoons_20261209T220106Z.tar.gz`, layout seed 1734979148, judged parameters, no disturbance.

| Number | Meaning | Field |
|---|---|---|
| 9 of 10, 0 false | Correct reports; marker 2 missed | `sites_found`, `false_reports` |
| 9 of 9 within 10 s | Every find had its image at the GCS inside 10 s | `in_deadline` |
| 0.43 s median | Detection to report at the GCS; p95 0.63 s | `detect_to_gcs_p50_s` |
| 46.5 min | Mission time | `mission_min` |
| 3.2 % | Packet loss (worked above) | `1 − pdr_all` |
| 30/30 | Report packets delivered (re-sends included; 9 sites) | network `report` |
| 0 s | Search-line downtime over 23,491 checks | `numbers.json` |
| 24.99 m | Closest airborne pair (gimbal_1 and gimbal_13 at 542.0 s, over the apron, different layers) | bag check |
| 0 | Geofence violations | fence check |
| 306.7 s | Mean time from a site appearing to its detection | `spawn_to_detect_mean_s` |
| 0.36 m | Mean geolocation error of reported sites | `geoloc_err_mean_m` |
| 1161.5 s | Longest sortie, against T_MAX 1200 s | bag check |
| ×37.7 | Video speed: 00:00:16 → 00:47:00 in 74 s, every 34th frame | video log |

::: qa Why 30 report packets for 9 sites?
A find is re-sent every `plan_refresh_s` (10 s) until a GCS plan lists it with its image complete, and the same marker can be found by more than one drone. Every one of the 30 arrived, and all 480 image fragments (30 × 16).
:::

## Slide 10: (b) changed .yaml {#n10}

| | T_MAX 15 (`fin_b_tm15_s1734`) | R_COMM 50 (`fin_b_r50_s1734`) |
|---|---|---|
| Changed | T_MAX 20 → 15 min | R_COMM 100 → 50 m |
| Line | 9 slots, 90 m, 80.0 s, 13 drones | 14 slots, 47.5 m, 74.0 s, 18 drones |
| Sites found | 10 of 10 | 8 of 10 (markers 6 and 7 missed) |
| Within 10 s | 9 of 10 | 6 of 8 |
| Mission time | 49.6 min | 53.3 min |
| Packet loss | 5.8 % | 4.5 % |
| Report packets | 23 of 24 | 25 of 27 |
| Search-line downtime | 0 s | 0 s |
| Closest pair | 25.05 m | 24.91 m |
| Geofence | 0 | 0 |
| Longest sortie | 861.5 s against 900 s | — |
| Hand-overs | 33 | 37 |
| Video | ×50.3, 60 s | ×54.4, 60 s |

Reasons, from the flight write-ups:

- **R_COMM 50 misses.** Markers 6 and 7 were never under a camera. Closest pass at search height after each appeared: 72.5 m (marker 6, gimbal_23) and 31.6 m (marker 7, gimbal_19), against a footprint of 31.1 m either side. In the T_MAX 15 flight drones passed 19.9 m and 21.4 m from them and both were found. The twin flew the same case and found 10 of 10: the uavsim paths differed enough to miss both.
- **Marker 2.** Missed in both judged-parameter flights on this layout; found by the T_MAX 15 flight (2079.0 s) and the R_COMM 50 flight (1932.3 s).
- **Undelivered report packets.** In both flights every site that was reported reached the GCS; the missing packets are duplicates or re-sends.

## Slide 11: (c) communication resilience {#n11}

Flight `fin_cdef_s1734`, archive `hackatoons_20261211T143056Z.tar.gz`, judged parameters plus inject file `inject_q3r_ab`. Mission seconds = sim seconds − 30.6.

| Number | Meaning | Source |
|---|---|---|
| 90 s (10:30–12:00) | GCS radio off, mission 600–690 s (90.2 s) | inject file; README |
| 11:45 | A scheduled hand-over during the outage (sim 705.4 s) | event log |
| 29/29 | Report packets delivered over the whole flight | network `report` |
| 150 s of 20 % loss | Every link drops 20 % of packets, mission 1050–1200 s; images 464/464 | inject; network `image` |
| 89.7 % | Line checks with a route, *including* the outage and the gaps after two losses (`line_pct` 89.72) | `numbers.json` |
| 47.5 min | Mission time | `mission_min` |
| 2.0 % | Packet loss | `1 − pdr_all` |
| 82.2 / 266.6 s | Routes back after the gate relay loss and the line drone loss | `route_back_s` |
| 24.84 m | Closest pair (gimbal_1/13 over the apron, 45.2 m and 20.5 m up) | bag check |
| ×5.1 | 00:10:19 → 00:12:29 in 26 s, every 6th frame | video log |

## Slide 12: (d) relay and role management {#n12}

| Number | Meaning | Source |
|---|---|---|
| 22:10 | Emergency region marked at (−300, −300), mission 1300 s | inject; README |
| 350.5 s | When the line was due over the region; turning early was not safe | GCS event |
| 203.5 s | Mark to dispatch: the first spare route that passed every check and beat the line | GCS event |
| 25:42 | gimbal_17 launches (sim 1542 s), eta 130.2 s | event log |
| 298.1 s (27:08) | Mark to first drone within 20 m of the region (within 50 m at 294.6 s; overhead at 333.6 s) | pose log |
| 32 hand-overs | 31 conveyor steps on the clock + 1 launch turn handed to a spare (gimbal_16) after the loss | `relay_reallocations`, `planned_reallocations` |
| ×12.0 | 00:21:59 → 00:27:17 in 26 s, every 12th frame | video log |

## Slide 13: (e) fault recovery {#n13}

| Number | Meaning | Source |
|---|---|---|
| 25:30 | Gate relay gimbal_9 switched off (mission 1500 s) | inject |
| 0.2 s | Silence when it was declared lost (`switched_off`: our panel issued the command) | GCS event |
| 11.9 s | Loss to bridge order (gimbal_23) | GCS event |
| 26:05 | Bridge launches (sim 1565 s) | event log |
| 82.2 s (26:52) | Loss to every line drone routed again | `numbers.json` `route_back_s` |
| 0.0 s | `conveyor_recovery_s` for the gate: every slot was still held (the gate is a link slot) | `flights.json` |
| 266.6 s | Line drone gimbal_11 (slot 6, mission 900 s): routes back; every slot held after 272.6 s | `route_back_s`, `conveyor_recovery_s` |
| 80 s, 7 `bridge_none` | No spare was free for 80 s after the mid-line loss; bridge gimbal_18 ordered then, launched at sim 1092 s | README |
| ×5.1 | 00:25:19 → 00:27:07 in 21 s, every 5th frame | video log |

::: warn Say this precisely
"Detected in 0.2 s" is the drone's silence when the GCS declared it lost. The switch-off came through our own evaluators' panel, so the GCS knew at once. An unannounced failure is detected from silence: at least the 5 s heartbeat timeout. See [Q&A: detection](qa.html#q-detect).
:::

## Slide 14: the disturbed flight as data {#n14}

The chart plots, for every state message from minute 8 to 29.5, how many line drones on station had a route (blue) and how many did not (grey). 23,542 line positions in all, 21,123 with a route (89.7 %). Grey blocks: the 90 s GCS outage (no GCS to route to), then the gaps after each loss, shrinking as the bridges arrive (266.6 s, 82.2 s). The 20 % loss window leaves no grey: routes exist, packets are retried.

| Disturbance | Detected | Answer | Recovered |
|---|---|---|---|
| GCS radio off 90 s | GCS knows its own outage | line keeps the clock; finds held on board | GCS re-plans on return |
| Line drone off (gimbal_11) | 0.5 s | turn to gimbal_16; bridge after 80 s wait | routed 266.6 s; slots 272.6 s |
| 20 % packet loss 150 s | — | per-hop retries, re-sends | reports 29/29, images 464/464 |
| Emergency (−300, −300) | marked by operator | spare when its route beats the line (203.5 s) | within 20 m at 298.1 s |
| Gate relay off (gimbal_9) | 0.2 s | bridge gimbal_23 after 11.9 s | routed 82.2 s |

## Slide 15: safety {#n15}

| Flight | Closest airborne pair |
|---|---|
| (b) T_MAX 15 | 25.05 m |
| (a) | 24.99 m |
| (c)–(e) 2nd layout | 24.97 m |
| (b) R_COMM 50 | 24.91 m |
| (c)–(e) | 24.84 m |
| (a) 2nd layout | 24.75 m |

- **Why about 25 m every time:** planning keeps R_SAFE + `separation_buffer_m` 5 m = 25 m between slots and layers.
- **Zeros, all six flights:** pose samples below R_SAFE; drones outside the geofence; sorties over T_MAX.
- **Twin, same code:** 75 flights (15 cases × 5 seeds, `eval_results/finale_twin_sweep_20261210`), 0 hard-constraint events; closest pair 20.01 m in the R_SAFE 15 case.
- Video ×9.5: 00:00:16 → 00:04:55 in 29 s, every 10th frame.

## Slide 16: all flights {#n16}

| Flight | Changed | Sites | Within 10 s | Mission | Loss | Reports | Downtime | Min sep | Fence |
|---|---|---|---|---|---|---|---|---|---|
| (a) | nothing | 9/10 | 9/9 | 46.5 min | 3.2 % | 30/30 | 0 s | 24.99 m | 0 |
| (a) 2nd layout | layout | 9/10 | 6/9 | 46.5 min | 3.6 % | 44/44 | 0 s | 24.75 m | 0 |
| (b) T_MAX 15 | T_MAX 20→15 | 10/10 | 9/10 | 49.6 min | 5.8 % | 23/24 | 0 s | 25.05 m | 0 |
| (b) R_COMM 50 | R_COMM 100→50 | 8/10 | 6/8 | 53.3 min | 4.5 % | 25/27 | 0 s | 24.91 m | 0 |
| (c)–(e) | 5 disturbances | 9/10 | 9/9 | 47.5 min | 2.0 % | 29/29 | back in 82.2/266.6 s | 24.84 m | 0 |
| (c)–(e) 2nd layout | layout + 5 | 10/10 | 8/10 | 47.5 min | 1.8 % | 39/40 | back in 82.1/331.0 s | 24.97 m | 0 |

Notes on the second layout (seed 1702828741):

- **(a) 2nd layout** had the one false report: "marker 7" at 418.3 s from gimbal_1, a 6.1 px patch (real decodes 9.3–23.8 px). The GCS then dropped the real marker 7 as a duplicate. Late images (carried home by spares): marker 6 294.5 s, marker 1 222.4 s, marker 9 86.2 s.
- **(c)–(e) 2nd layout**: 10/10; late images marker 6 310.4 s and marker 1 298.3 s.
- **Why a second layout at all:** every flight on the hand-in layout with judged parameters misses marker 2. Five fresh seeds were drawn and committed (`235a100d`) before any was looked at, each was flown in the twin, and 1702828741 was picked; all five seeds' results are published (`eval_results/finale_seed_pick_20261210/README.md`). The selection measure was chosen after the twin runs. Say so plainly if asked.

## Slide 18: limits {#n18}

| Number | Meaning |
|---|---|
| 55 of 60 | Sites found across the six flights (9 + 9 + 10 + 8 + 9 + 10) |
| 47 of 55 | Finds at the GCS within 10 s (9 + 6 + 9 + 6 + 9 + 8) |
| 0 | Safety limits crossed |
| 2 of 60, same site | Marker 2 on the hand-in layout, judged parameters, two flights |
| 2 of 60 at R_COMM 50 | Markers 6 and 7, never under a camera |
| 1 of 60 after a false report | Real marker 7 dropped as a duplicate on the 2nd layout |
| 8 of 55 late, 86–579 s | Spares found them out of range and carried the image home (largest: marker 7 in the T_MAX 15 flight, 579.4 s) |
| 82.2 s / 266.6 s | Line recovery at the gate and mid-line |

## Slide 19: summary {#n19}

| Tile | Number | Flight |
|---|---|---|
| Mission completion 25 % | 9 of 10, all 9 within 10 s; 10 of 10 in two other flights | (a); (b) T_MAX 15 and (c)–(e) 2nd layout |
| Communication 25 % | 29 of 29 through 20 % loss and a 90 s GCS outage | (c)–(e) |
| Relay & roles 20 % | 32 hand-overs, 31 on the clock, 1 re-assigned | (c)–(e) |
| Fault recovery 15 % | 82.2 s gate relay lost → line routed; detected in 0.2 s; 266.6 s mid-line | (c)–(e) |
| Safety 10 % | 0 breaches of R_SAFE, geofence or T_MAX in 6 flights; closest 24.75 m | all six |
| Innovation 5 % | 0 s search-line downtime in all 4 flights without a failure | (a), (a) 2nd, (b) ×2 |

## Backup slides 20–23 {#n20}

- **Slide 20.** Archive names, SHA-256 prefixes, parameters and seeds for the six flights: [Pitch: slide 20](pitch.html#s20). Re-check commands: `python tools/uavsim_bag_check.py <archive> --r-safe 20 --t-max-s 1200`; `python docs/report/flight_metrics.py`.
- **Slide 21.** Line designer outputs at the three settings: [Pitch: slide 21](pitch.html#s21).
- **Slide 22.** Whole-mission videos: (c)–(e) ×20.4 (140 s, every 21st frame); 2nd layout ×71.7 (40 s, every 83rd frame).
- **Slide 23.** Flight (a) site by site: [Pitch: slide 23](pitch.html#s23). Fastest find after appearing: marker 6, 105.1 s; slowest: marker 7, 618.5 s.

## Twin numbers in one place {#twin}

Say "twin" every time.

| Number | What | Source |
|---|---|---|
| 75 flights, 0 hard-constraint events | Finale sweep: 15 cases × 5 seeds (base, R_COMM 50/75, R_SAFE 15/25, T_MAX 15/25, 20 % loss, BER 10⁻³, GCS outage, combined, fleet 16/20, 6 or 14 sites) | `eval_results/finale_twin_sweep_20261210` |
| 20.01 m | Closest pair in that sweep, R_SAFE 15 case | same |
| 44 of 50 | Sites found at R_COMM 75 over 5 seeds | same |
| 80 flights, 10/10 sites in all | Stage 2: 8 profiles × 10 seeds | Stage 2 report |
| 95.9 % | Report PDR in the combined-disturbance profile | Stage 2 report |
| 3.7 % | 95 % upper bound on the rate of a hard-constraint event per flight, from 80 event-free flights | Stage 2 report |
| 7 of 11 | Quantities that agree between twin and uavsim on the same layout (equal counts, event times within 5 s) | Stage 2 report, Table 9.3 |
| 0.2 → 7.4; 4.2 → 0; 7.2 → 10.0; 41.6 → 78.4 % | Earlier separate-roles design against C-DAWN, seeds 1–5 | Stage 2 report |
| median 457 s | Wall time per twin flight | sweep log |
