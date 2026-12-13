# 7. Literature review in depth

<p class="lead">Every work on slide 4, what it actually does, what C-DAWN takes from it, and how C-DAWN differs; then closely related work a judge may raise. Every reference was checked against the publisher or an indexed record; where a detail could not be confirmed, this page says so. Describe papers only as far as this page does: do not add results from memory.</p>

::: note In plain words
Every part of C-DAWN has a known ancestor: coverage planning, relay chains, recharging rotations, store-and-forward delivery, collision avoidance. What is new is the integration: one turning line whose drones search and relay at once, rotated for batteries by a clock that needs no message, with separation planned into the formation. Know the ancestors by name and idea, and never claim a single component as new.
:::

<figure class="slide"><img src="img/slides/s04.jpg" alt="Slide 4: literature review" loading="lazy"><figcaption>Slide 4. Six areas, the closest prior work, and the difference.</figcaption></figure>

## What is new, in one paragraph {#new}

No single component is new. Coverage planning, relay placement, persistent coverage with recharging, task allocation, delay-tolerant delivery, ETX routing and reciprocal collision avoidance all exist. In a swarm they conflict: relays run out of battery, searchers fly out of range, auctions need the radio under attack, and reactive avoidance fights the formation. C-DAWN's contribution is to **make them one structure** under the problem's two limits (10 s reporting, 20 min endurance): a rotating line that is at once the search pattern, the relay chain and the separation plan, rotated through battery cycles by a clock every drone computes without a message. It is implemented and measured: in our **twin** (seeds 1–5), against our own earlier separate-roles design, reports within 10 s rose from 0.2 to 7.4 of 10 and separation breaches fell from 4.2 to 0 per flight; in **uavsim**, six finale flights on the submitted code kept zero search-line downtime whenever nothing failed and crossed no safety limit.

::: say If asked "what is novel?"
The integration. Each prior work solves one piece; we make the searchers the relay chain, turn battery rotation into a clock that needs no message, and plan separation into the formation. We don't claim any single component as new.
:::

## Coverage path planning {#coverage}

### Galceran & Carreras 2013 {#galceran}

E. Galceran and M. Carreras, "A survey on coverage path planning for robotics", *Robotics and Autonomous Systems* 61(12):1258–1276, 2013, doi 10.1016/j.robot.2013.09.004.

- **What it is.** A survey of coverage path planning: finding a path that passes a sensor over every point of an area while avoiding obstacles. It classifies methods (classical exact and approximate cell decompositions such as boustrophedon, grid-based methods, multi-robot methods) and discusses completeness and cost.
- **What we take.** The framing of search as coverage, and the lawnmower sweep as the baseline every judge knows.
- **Difference.** Classical coverage assumes the targets exist from the start and treats communication as free. Our sites appear over 30 minutes and every find must reach the GCS within 10 s over a 100 m radio, so the pattern must also be a relay chain and must revisit.

### Cabreira, Brisolara & Ferreira 2019 {#cabreira}

T. M. Cabreira, L. B. Brisolara and P. R. Ferreira Jr., "Survey on coverage path planning with unmanned aerial vehicles", *Drones* 3(1):4, 2019, doi 10.3390/drones3010004.

- **What it is.** A survey focused on UAVs: area decomposition, back-and-forth and spiral patterns, energy-aware planning, and multi-UAV area partitioning.
- **What we take.** Multi-UAV coverage usually splits the area among drones; we checked that idea against the radio limit.
- **Difference.** Partitioning sends drones away from each other, which breaks the relay chain at 100 m range. Our drones share one moving line, so coverage and connectivity come together.

## Relay placement and connectivity {#relay}

### Burdakov et al. 2010 {#burdakov}

O. Burdakov, P. Doherty, K. Holmberg, J. Kvarnström and P.-M. Olsson, "Relay positioning for unmanned aerial vehicle surveillance", *International Journal of Robotics Research* 29(8):1069–1087, 2010. (An earlier version appeared at RSS 2009.)

- **What it is.** Placing UAV relays to link a base station to a surveillance UAV with obstacles in the way, as a graph search: find a chain of relay positions with free line of sight between neighbours, minimising the number of relays or trading it against chain quality. The papers use dual ascent and a modified Bellman-Ford approach.
- **What we take.** A relay chain as the way to reach a far sensor.
- **Difference.** Their relays are dedicated and their target is given; ours search while relaying, the chain sweeps the area, and it is rebuilt every 91 s as drones rotate for batteries.

### Zavlanos, Egerstedt & Pappas 2011 {#zavlanos}

M. M. Zavlanos, M. B. Egerstedt and G. J. Pappas, "Graph-theoretic connectivity control of mobile robot networks", *Proceedings of the IEEE* 99(9):1525–1540, 2011, doi 10.1109/JPROC.2011.2157884.

- **What it is.** A review of controllers that keep a mobile robot network connected while the robots move, including methods that keep the algebraic connectivity (the Fiedler value, λ₂ of the Laplacian) positive, and distributed versions.
- **What we take.** Connectivity as a constraint to be maintained, measured on the communication graph.
- **Difference.** Those controllers maintain connectivity reactively during arbitrary motion. We get connectivity by construction from the geometry (spacing below R_COMM) and the schedule, and measure it directly: zero search-line downtime in every uavsim flight without a failure.

## Persistent coverage with recharging {#persistent}

### Nigam et al. 2012 {#nigam}

N. Nigam, S. Bieniawski, I. Kroo and J. Vian, "Control of multiple UAVs for persistent surveillance: algorithm and flight test results", *IEEE Transactions on Control Systems Technology* 20(5):1236–1251, 2012, doi 10.1109/TCST.2011.2167331.

- **What it is.** Persistent surveillance with multiple UAVs: a semi-heuristic control policy to revisit cells, and a health-monitoring policy (formulated with linear programming) that sends vehicles to refuel so the mission continues beyond one vehicle's endurance; with flight tests.
- **What we take.** Persistence beyond a single battery needs a refuelling policy built into the plan.
- **Difference.** Their refuelling is decided by a policy over vehicle health. Ours is a fixed conveyor: the period is computed so every sortie fits T_MAX by construction, and every drone knows its turn from a roster, so no decision (and no message) is needed in flight.

### Toksoz et al. 2011 (related) {#toksoz}

T. Toksoz, J. Redding, M. Michini, B. Michini, J. P. How, M. Vavrina and J. Vian, "Automated battery swap and recharge to enable persistent UAV missions", *AIAA Infotech@Aerospace 2011*, doi 10.2514/6.2011-1405 ([MIT DSpace](https://dspace.mit.edu/handle/1721.1/81474)).

- **What it is.** A hardware station that swaps and charges batteries for several small UAVs, shown in a multi-agent persistent surveillance mission in an indoor flight test facility.
- **Why it matters to us.** It shows that our 90 s on-pad swap assumption has a hardware path: automatic swapping exists. Use it if asked "is a 90 s swap realistic?" (say it is an assumption, and that automated swap stations have been demonstrated).

## Task allocation {#allocation}

### Choi, Brunet & How 2009 {#cbba}

H.-L. Choi, L. Brunet and J. P. How, "Consensus-based decentralized auctions for robust task assignment", *IEEE Transactions on Robotics* 25(4):912–926, 2009, doi 10.1109/TRO.2009.2022423.

- **What it is.** CBAA and CBBA: each agent bids for tasks (bundles of tasks in CBBA) using its local information, and a consensus phase resolves conflicts between agents. The paper proves convergence to a conflict-free assignment under stated conditions and robustness to inconsistent situational awareness.
- **What we take.** Robust decentralised assignment is possible; consensus is the cost.
- **Difference.** The consensus phase needs messages to propagate across the network, and our radio is exactly what the evaluators attack (GCS outage, 20 % loss, node loss). Our routine assignment (who enters the line next) is a deterministic roster every drone computes alone, so it survived the 90 s GCS outage in uavsim flight (c)–(e) with a hand-over during it. We assign on demand only the rare events (a lost drone's turns, bridges, emergencies), centrally at the GCS.

::: qa "Why not CBBA?" {#q-cbba-short}
Because the radio is the thing under attack, and CBBA's consensus needs it. Our turns need no message at all; we allocate only rare events, centrally. Full answer: [Q&A](qa.html#q-cbba).
:::

## Delay-tolerant delivery {#dtn}

### Fall 2003 {#fall}

K. Fall, "A delay-tolerant network architecture for challenged internets", *ACM SIGCOMM 2003*, pp. 27–34.

- **What it is.** An architecture for networks where end-to-end paths may not exist: an overlay "bundle" layer with store-and-forward, custody transfer and naming across very different underlying networks.
- **What we take.** Store-and-forward: a packet waits at the furthest node it reached; a find waits on the drone until a route exists.
- **Difference.** We use only the store-and-forward idea, inside one swarm, with an application-level acknowledgement (the GCS's plan lists the marker with its image complete).

### Zhao, Ammar & Zegura 2004 {#ferries}

W. Zhao, M. Ammar and E. Zegura, "A message ferrying approach for data delivery in sparse mobile ad hoc networks", *ACM MobiHoc 2004*, pp. 187–198, doi 10.1145/989459.989483.

- **What it is.** Message ferries: special nodes that move on purpose to carry data between disconnected nodes, with ferry routes designed for delivery.
- **What we take.** A spare searching out of range is a ferry for its own finds: it carries them home.
- **Difference.** Our ferries are not routed for delivery; they search, and delivery happens when they return. That is why 8 of 55 uavsim finds arrived late (86–579 s).

### De Couto, Aguayo, Bicket & Morris 2003 {#etx}

D. S. J. De Couto, D. Aguayo, J. Bicket and R. Morris, "A high-throughput path metric for multi-hop wireless routing", *ACM MobiCom 2003*, pp. 134–146.

- **What it is.** The ETX metric: the expected number of transmissions (with retries) to deliver a packet over a link, from measured forward and reverse delivery ratios; route by the sum. On their 802.11b testbed it gave up to twice the throughput of minimum-hop routing, with DSDV and DSR.
- **What we take.** ETX link weights and shortest-ETX routes from the GCS.
- **Difference.** None in principle; we compute ETX from each radio's own estimate of link BER and recompute routes every tick as the line moves.

## Collision avoidance {#avoidance}

### van den Berg, Guy, Lin & Manocha 2011 {#orca}

J. van den Berg, S. J. Guy, M. Lin and D. Manocha, "Reciprocal n-body collision avoidance", in *Robotics Research* (ISRR), Springer Tracts in Advanced Robotics vol. 70, 2011, pp. 3–19.

- **What it is.** ORCA: each agent computes, for each neighbour, a half-plane of velocities that avoids collision for a time horizon, assuming the neighbour takes half the responsibility; it picks the velocity closest to its preferred one by a low-dimensional linear program. Released as the RVO2 library.
- **What we take.** Reciprocity (each drone takes half), velocity-space reasoning, and a time horizon.
- **Difference.** We sample velocities (16 headings × 4 speeds, plus vertical rates) and score them, rather than solve ORCA's LP, and add a right-of-way bias and the geofence. And it is only the last line: separation comes from the planned slots and layers.

### Wang, Ames & Egerstedt 2017 {#cbf}

L. Wang, A. D. Ames and M. Egerstedt, "Safety barrier certificates for collisions-free multirobot systems", *IEEE Transactions on Robotics*, 2017. **Volume and page numbers not verified**: cite by authors, title, venue and year only.

- **What it is.** Control barrier functions for multi-robot collision avoidance: a quadratic program minimally modifies each robot's nominal controller so that pairwise safety constraints stay satisfied; the constraints can be split among robots to decentralise.
- **What we take.** The principle of a minimally invasive safety filter around a nominal controller.
- **Difference.** Ours is a sampled velocity filter, not a QP, and we make it rarely necessary by separating drones in the plan.

## Related work a judge may raise {#related}

### UAV networks for civil applications (survey) {#hayat2016}

S. Hayat, E. Yanmaz and R. Muzaffar, "Survey on unmanned aerial vehicle networks for civil applications: a communications viewpoint", *IEEE Communications Surveys & Tutorials* 18(4):2624–2661, 2016, doi 10.1109/COMST.2016.2560343.

- **What it is.** A survey of UAV network requirements for civil applications from 2000 to 2015, including search and rescue, from the communications side: quality-of-service needs, data volumes and network-relevant mission parameters.
- **Use it for:** "Are you aware of how others network UAV swarms?" It frames our choice: a multi-hop air-to-air network back to one ground station.

### Search and rescue with connectivity as a goal {#hayat2020}

S. Hayat, E. Yanmaz, C. Bettstetter and T. X. Brown, "Multi-objective drone path planning for search and rescue with quality-of-service requirements", *Autonomous Robots*, 2020, doi 10.1007/s10514-020-09926-9.

- **What it is.** Multi-UAV search and rescue where communication is a mission goal: drones search, inform the base of a find, and monitor it with good link quality. It builds on a centralised strategy that searches and connects simultaneously, and proposes variants that trade search against quality of service.
- **How C-DAWN differs.** Closest in spirit to us: both treat "find and get it home" as one problem. Their planning optimises paths per mission; ours fixes a structure (a rotating chain) that is always linked, and adds battery rotation over a mission longer than one battery, which the abstract does not address. Do not claim more about their results than this.

### UAVs as wireless relays {#zeng2016}

Y. Zeng, R. Zhang and T. J. Lim, "Wireless communications with unmanned aerial vehicles: opportunities and challenges", *IEEE Communications Magazine* 54(5):36–42, 2016, doi 10.1109/MCOM.2016.7470933.

- **What it is.** An overview of UAV-aided communication, including UAVs as aerial base stations and mobile relays.
- **Use it for:** the general case for mobile UAV relays. Our relays are not added for communication alone: every relay is also a searcher.

### Rotary-wing energy model {#zeng2019}

Y. Zeng, J. Xu and R. Zhang, "Energy minimization for wireless communication with rotary-wing UAV", *IEEE Transactions on Wireless Communications*, 2019 (cited in our Stage 2 report). A propulsion power model for rotary-wing UAVs as a function of speed. We take T_MAX as given; this model is what one would use to predict T_MAX for a real airframe.

### ArUco {#aruco}

S. Garrido-Jurado, R. Muñoz-Salinas, F. J. Madrid-Cuevas and M. J. Marín-Jiménez, "Automatic generation and detection of highly reliable fiducial markers under occlusion", *Pattern Recognition*, 2014 (cited in our Stage 2 report). The marker system the organisers' sites use and OpenCV implements.

### BVLOS swarm systems {#bvlos}

We did not find a peer-reviewed BVLOS swarm search system we could verify in time to cite. If asked, say so, and point to what we do know: in India, BVLOS needs specific permission, and the Ministry of Civil Aviation granted conditional exemptions for experimental BVLOS trials in 2021 ([Regulation](regulation.html#bvlos)).

## How to answer "how is this different from X?" {#diff}

| If they say | Say |
|---|---|
| "This is just a relay chain (Burdakov)." | Their relays are dedicated and the target fixed; ours search while relaying, sweep the area and rotate through batteries every 91 s. |
| "Use connectivity control (Zavlanos)." | We get connectivity by geometry and schedule, and measure it: zero search-line downtime in uavsim without a failure. Reactive connectivity control would fight the coverage motion. |
| "Use CBBA." | Consensus needs the radio under attack; our routine turns need no message, and survived a 90 s GCS outage in uavsim. |
| "This is persistent surveillance (Nigam)." | Their refuelling is a policy decision; ours is a clock that fits T_MAX by construction, with no in-flight decision. |
| "Use ORCA / barrier certificates." | We do, in spirit, as the last line; separation comes from slots and layers, which is why the closest pair stays at 24.75–25.05 m in uavsim. |
| "Hayat et al. already do search with connectivity." | Agreed, closest in spirit; we add a fixed always-linked structure and battery rotation over a mission longer than one battery. |

## References {#refs}

1. Galceran, E., Carreras, M. A survey on coverage path planning for robotics. *Robotics and Autonomous Systems* 61(12):1258–1276, 2013. doi 10.1016/j.robot.2013.09.004
2. Cabreira, T. M., Brisolara, L. B., Ferreira Jr., P. R. Survey on coverage path planning with unmanned aerial vehicles. *Drones* 3(1):4, 2019. doi 10.3390/drones3010004
3. Burdakov, O., Doherty, P., Holmberg, K., Kvarnström, J., Olsson, P.-M. Relay positioning for unmanned aerial vehicle surveillance. *IJRR* 29(8):1069–1087, 2010.
4. Zavlanos, M. M., Egerstedt, M. B., Pappas, G. J. Graph-theoretic connectivity control of mobile robot networks. *Proc. IEEE* 99(9):1525–1540, 2011. doi 10.1109/JPROC.2011.2157884
5. Nigam, N., Bieniawski, S., Kroo, I., Vian, J. Control of multiple UAVs for persistent surveillance: algorithm and flight test results. *IEEE TCST* 20(5):1236–1251, 2012. doi 10.1109/TCST.2011.2167331
6. Choi, H.-L., Brunet, L., How, J. P. Consensus-based decentralized auctions for robust task assignment. *IEEE T-RO* 25(4):912–926, 2009. doi 10.1109/TRO.2009.2022423
7. Fall, K. A delay-tolerant network architecture for challenged internets. *ACM SIGCOMM*, pp. 27–34, 2003.
8. Zhao, W., Ammar, M., Zegura, E. A message ferrying approach for data delivery in sparse mobile ad hoc networks. *ACM MobiHoc*, pp. 187–198, 2004. doi 10.1145/989459.989483
9. De Couto, D. S. J., Aguayo, D., Bicket, J., Morris, R. A high-throughput path metric for multi-hop wireless routing. *ACM MobiCom*, pp. 134–146, 2003.
10. van den Berg, J., Guy, S. J., Lin, M., Manocha, D. Reciprocal n-body collision avoidance. *Robotics Research*, STAR vol. 70, pp. 3–19, Springer, 2011.
11. Wang, L., Ames, A. D., Egerstedt, M. Safety barrier certificates for collisions-free multirobot systems. *IEEE T-RO*, 2017. (Volume and pages not verified.)
12. Toksoz, T., Redding, J., Michini, M., Michini, B., How, J. P., Vavrina, M., Vian, J. Automated battery swap and recharge to enable persistent UAV missions. *AIAA Infotech@Aerospace*, 2011. doi 10.2514/6.2011-1405
13. Hayat, S., Yanmaz, E., Muzaffar, R. Survey on unmanned aerial vehicle networks for civil applications: a communications viewpoint. *IEEE COMST* 18(4):2624–2661, 2016. doi 10.1109/COMST.2016.2560343
14. Hayat, S., Yanmaz, E., Bettstetter, C., Brown, T. X. Multi-objective drone path planning for search and rescue with quality-of-service requirements. *Autonomous Robots*, 2020. doi 10.1007/s10514-020-09926-9
15. Zeng, Y., Zhang, R., Lim, T. J. Wireless communications with unmanned aerial vehicles: opportunities and challenges. *IEEE Communications Magazine* 54(5):36–42, 2016. doi 10.1109/MCOM.2016.7470933
16. Zeng, Y., Xu, J., Zhang, R. Energy minimization for wireless communication with rotary-wing UAV. *IEEE TWC*, 2019.
17. Garrido-Jurado, S., Muñoz-Salinas, R., Madrid-Cuevas, F. J., Marín-Jiménez, M. J. Automatic generation and detection of highly reliable fiducial markers under occlusion. *Pattern Recognition*, 2014.
