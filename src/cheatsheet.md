# 3. Numbers cheat-sheet

<p class="lead">One page. Every figure the talk uses, with its flight. All <b>uavsim</b> on code <code>c68721a</code> unless marked <b>twin</b>. Print this page (it prints cleanly) and read it the morning of the finale. Definitions and sources: <a href="numbers.html">Every number explained</a>.</p>

## The world and the limits {#world}

| | |
|---|---|
| Forest | 1 km × 1 km, x, y ∈ [−500, 500] m; GCS at x = −615 m |
| Sites | 10, appearing at random over 30 min; report + image within 10 s |
| Fleet | 24 Iris quadcopters, one RGB gimbal camera each |
| R_COMM / R_SAFE / T_MAX | 100 m / 20 m / 20 min |
| Far corner | about 1.22 km from the GCS, about 12 hops |
| Weights | completion 25, communication 25, relay & roles 20, fault recovery 15, safety 10, innovation 5 % |

## The design {#design}

| | Judged | T_MAX 15 | R_COMM 50 |
|---|---|---|---|
| Slots | 11 | 9 | 14 |
| Spacing | 95.0 m (0.95 R_COMM) | 90.0 m | 47.5 m |
| Hand-over period | 90.85 s | 80.0 s | 74.0 s |
| Drones in rotation | 14 of 24 | 13 | 18 |
| Forest under the line | 69 % | 51 % | 50 % |
| Hand-overs flown | 32 | 33 | 37 |

Search layer 20 m; return layer 45 m; landing budget 36.5 s; take-off 26.25 s; swap 90 s; planning separation R_SAFE + 5 = 25 m; filter look-ahead 6 s; geofence margins 2 m planned, 1 m enforced.

Radio model: link only within R_COMM (cap 100 m); exponent 2.2; 10 dB at the edge; BPSK; 2 Mbit/s; 4 retries per hop; report 40 B; image 16 kB in 16 × 1 kB; time-to-live 300 s; re-send every 10 s until acknowledged.

## The six flights {#flights}

| Flight | Sites | ≤10 s | Mission | Loss | Reports | Line downtime | Min sep | Fence |
|---|---|---|---|---|---|---|---|---|
| (a) `fin_a_b100` | 9/10 | 9/9 | 46.5 min | 3.2 % | 30/30 | 0 s | 24.99 m | 0 |
| (a) 2nd layout `fin_a_s1702` | 9/10 (+1 false) | 6/9 | 46.5 min | 3.6 % | 44/44 | 0 s | 24.75 m | 0 |
| (b) T_MAX 15 `fin_b_tm15_s1734` | 10/10 | 9/10 | 49.6 min | 5.8 % | 23/24 | 0 s | 25.05 m | 0 |
| (b) R_COMM 50 `fin_b_r50_s1734` | 8/10 | 6/8 | 53.3 min | 4.5 % | 25/27 | 0 s | 24.91 m | 0 |
| (c)–(e) `fin_cdef_s1734` | 9/10 | 9/9 | 47.5 min | 2.0 % | 29/29 | back in 82.2 / 266.6 s | 24.84 m | 0 |
| (c)–(e) 2nd layout `fin_cdef_s1702` | 10/10 | 8/10 | 47.5 min | 1.8 % | 39/40 | back in 82.1 / 331.0 s | 24.97 m | 0 |

Totals: **55 of 60** sites, **47 of 55** within 10 s, **0** safety limits crossed, 8 late finds (86–579 s).

## Flight (a) in detail {#a}

Median find → GCS **0.43 s** (p95 0.63 s) · mean appear → find **306.7 s** · geolocation error **0.36 m** · longest sortie **1161.5 s** of 1200 · 0 false reports · packets 79,256 of 81,850 · line checks 23,491, all routed · all-airborne connectivity 80.9 % · marker 2 appeared at 1771.8 s, just behind the sweep.

## The disturbed flight (c)–(e) {#cde}

| When (sim clock) | What | Number |
|---|---|---|
| 10:30–12:00 | GCS radio off | 90 s; hand-over still at 11:45 |
| 15:30 | Line drone gimbal_11 off | declared 0.5 s; no spare free 80 s; routed 266.6 s; slots held 272.6 s |
| 18:00–20:30 | 20 % loss on every link | 150 s; reports 29/29; images 464/464 |
| 22:10 | Emergency at (−300, −300) | line due in 350.5 s; dispatch 203.5 s; within 20 m 298.1 s (27:08) |
| 25:30 | Gate relay gimbal_9 off | declared 0.2 s; bridge ordered 11.9 s; launched 26:05; routed 82.2 s (26:52) |

32 hand-overs = 31 on the clock + 1 re-assigned · line checks with a route 89.7 % (outage included) · median find → GCS 0.59 s.

## Twin {#twin}

75 flights, 15 cases × 5 seeds, **0** hard-constraint events (closest 20.01 m at R_SAFE 15) · Stage 2: 80 flights, 10/10 sites in all, upper bound 3.7 % per flight · separate roles → C-DAWN: within 10 s 0.2 → 7.4, breaches 4.2 → 0, sites 7.2 → 10.0, connectivity 41.6 → 78.4 % · 7 of 11 twin–uavsim quantities agree.

## Before the hand-in (uavsim, older code) {#past}

Flight B 1.04 m (runner fault, code `5439ba7`; re-flown as B2, 23.14 m) · Q4 12.79 m (R_SAFE 15, code `1547526`; fixed, twin 20.02 m, not re-flown in uavsim). Both are in the Stage 2 report.

## Archives {#archives}

| Flight | Archive | SHA-256 starts |
|---|---|---|
| (a) | `hackatoons_20261209T220106Z.tar.gz` | `3771a646` |
| (c)–(e) | `hackatoons_20261211T143056Z.tar.gz` | `d80352c1` |
| T_MAX 15 | `hackatoons_20261212T032256Z.tar.gz` | `271517e6` |
| R_COMM 50 | `hackatoons_20261212T165457Z.tar.gz` | `ac233d63` |
| (c)–(e) 2nd | `hackatoons_20261211T000804Z.tar.gz` | `9b65da63` |
| (a) 2nd | `hackatoons_20261210T125104Z.tar.gz` | `1281f827` |

Seeds: 1734979148 (hand-in layout), 1702828741 (second layout). Re-run cost: twin minutes; uavsim 300 s flight about 65 min; full 1 km uavsim flight about 10 h.
