# Last look before the pitch

<p class="lead">Read this in the ten minutes before you walk in. It is everything you might blank on: the story in one breath, the numbers that matter, the slide 4 papers in one line each, the parts of a real drone and their cost, the hardware and drone words, and the answers to the hardest questions. Nothing here is new; each line links to where it is explained. It prints on a few pages.</p>

## Walking in {#walk-in}

- **20 minutes, hard stop**, then 10 minutes of questions. If you run late, shorten the method slides, never the results.
- **Name the simulator beside every number:** "in uavsim" (the organisers') or "in our twin". Never "the simulator".
- **Answer recipe:** one-sentence answer, one number with its simulator, one limit if it matters, stop. 20 to 40 seconds.
- **Don't know?** "We haven't tested that; here is what we did test, and how we would test the rest." Never invent a number.
- **A weakness, said first, is a strength.** Don't hide the 9 of 10 or the late finds; explain them.

## The story in one breath {#story}

::: say
A line of drones turns about a relay beside the ground station, like a clock hand. Every drone on it searches and relays at once, spaced 0.95 of the radio range apart. A battery conveyor on a shared GPS clock keeps the line flying for the whole mission: a fresh drone enters at the gate, everyone moves out a slot, the oldest flies home. No message is needed to keep it turning. Spares search the rest, bridge holes and answer emergencies.
:::

**What is new:** not any single piece. The integration: the searchers *are* the relay chain, battery rotation is a clock that needs no message, and separation is planned into the formation.

## The numbers that matter {#numbers}

All uavsim on the submitted code (`c68721a`), unless marked twin. Full list: [cheat-sheet](cheatsheet.html).

| What | Number |
|---|---|
| The world | 1 km forest, 10 sites over 30 min, 24 Iris drones, R_COMM 100 m, R_SAFE 20 m, T_MAX 20 min, report + image in 10 s |
| The line | 11 slots, 95 m apart (0.95 × R_COMM), hand-over every 90.85 s, 14 of 24 drones rotating, 69 % of the forest under the line |
| Six finale flights | **55 of 60** sites found, **47 of 55** within 10 s, **0** safety limits crossed |
| Stage 2 scenario, flight (a) | 9 of 10 sites, all 9 within 10 s; median find to GCS **0.43 s**; longest sortie 1161.5 s of 1200; closest pair 24.99 m; geolocation error 0.36 m |
| Changed .yaml | T_MAX 15: 10 of 10, 9 slots, 80 s period · R_COMM 50: 8 of 10, 14 slots, 74 s period |
| Disturbed flight (c)–(e) | 90 s GCS outage, hand-over still on time · gate relay lost: bridge, routes back in **82.2 s** · line drone lost: 266.6 s · 20 % packet loss: 29 of 29 reports · emergency reached in 298.1 s |
| Twin | 75 flights (15 cases × 5 seeds), 0 hard-constraint events · 7 of 11 twin–uavsim quantities agree |
| Honest limits | Marker 2 missed (appeared just behind the sweep) · 8 finds late (86–579 s, found out of range by spares) · 1 false report in 6 flights · two separation breaches before the hand-in, both reported |

## Slide 4: the papers in one line {#papers}

Say the idea and the difference; never add results not on this page. Details: [Literature review](prior-art.html).

| Area | Paper | Their idea | Our difference |
|---|---|---|---|
| Coverage | Galceran & Carreras 2013 (survey) | Paths that pass a sensor over every point; lawnmower sweeps | They assume targets exist from the start and free communication; ours appear over 30 min and must reach the GCS in 10 s |
| Coverage | Cabreira et al. 2019 (UAV survey) | Split the area among drones | Splitting breaks the relay chain at 100 m; our drones share one moving line |
| Relays | Burdakov et al. 2010 | Place dedicated relays to reach a given target | Ours search while relaying, and the chain sweeps and rotates every 91 s |
| Connectivity | Zavlanos, Egerstedt & Pappas 2011 | Controllers that keep a moving network connected (λ₂ > 0) | We get connectivity by construction from spacing and schedule, and measure it |
| Persistence | Nigam et al. 2012 | A policy sends UAVs to refuel so surveillance continues | Ours is a fixed conveyor: every sortie fits T_MAX by construction, no decision in flight |
| Persistence | Toksoz et al. 2011 | Automatic battery swap and recharge station | Shows our 90 s swap assumption has a hardware path |
| Allocation | Choi, Brunet & How 2009 (CBBA) | Decentralised auctions with consensus | Consensus needs the radio, which is what gets attacked; our turns need no message |
| Delay tolerance | Fall 2003 | Store-and-forward when no end-to-end path exists | We use store-and-forward inside the swarm |
| Delay tolerance | Zhao, Ammar & Zegura 2004 | Message ferries carry data between disconnected nodes | Our spares carry their own finds home; why 8 finds were late |
| Routing | De Couto et al. 2003 (ETX) | Weigh each link by expected transmissions | Same idea, recomputed every tick as the line moves |
| Avoidance | van den Berg et al. 2011 (ORCA) | Reciprocal velocity obstacles, each takes half | We sample velocities instead of solving the LP, and it is only the last line of defence |
| Avoidance | Wang, Ames & Egerstedt 2017 | Barrier-function safety filter around a nominal controller | Ours is a sampled velocity filter, rarely needed because separation is planned |

## Parts of one real drone, and roughly what it costs {#parts}

What a single C-DAWN drone would carry on hardware. Prices are retail list prices seen in December 2026, converted at about **₹93 to the dollar** (the early-December rate), before shipping, import duty and GST, which raise the real price in India. A rough guide, not a quote. **We have not built or priced a real drone**: say so if asked, then give this.

| Part | What it does | Example | Approx. cost |
|---|---|---|---|
| Frame, 4 motors, 4 ESCs, propellers | Structure and lift; ESCs drive the motors | Holybro X500 v2 | in the kit below |
| Flight controller | Keeps the drone stable, follows our targets, runs failsafes; has the IMU and barometer inside | Pixhawk 6C running ArduPilot | in the kit |
| GPS + compass | Position, heading, and **GPS time, which drives our clock** | Holybro M10 | in the kit (about ₹4,000 alone) |
| Telemetry radio | Direct MAVLink link to the GCS for the safety pilot and monitoring | 915 MHz radio | in the kit |
| **Base kit total** | All of the above | Holybro PX4 Development Kit X500 v2 | **about ₹72,000** ($769) |
| Companion computer | Runs our code; talks MAVLink to the Pixhawk | Raspberry Pi 5 (ArUco) or Jetson Orin Nano Super (learned detector) | about ₹7,500 or ₹23,000 |
| Gimbal camera | Stabilised camera pointing down | SIYI A8 mini class | about ₹21,000–32,000 |
| Mesh radio | The relay links between drones: the heart of our line | Doodle Labs Mesh Rider class | about ₹1.2–1.5 lakh (the biggest cost) |
| Batteries | Energy; 2 or 3 per drone so one charges while one flies | 4S 5000 mAh LiPo | about ₹4,000–7,500 each |
| RC receiver | Lets a safety pilot take over | any ArduPilot-supported receiver | small; not priced here |

**Rough total: about ₹2.3–3 lakh per drone** (about $2,500–3,200), roughly half of it the mesh radio. For the 24 drones of the scenario that is on the order of **₹55–72 lakh** before the ground station, chargers and spares. A Wi-Fi mesh on commodity cards would cut the radio cost a lot, at the price of range and robustness; that trade is in [Hardware](hardware.html#radio).

Sources: [Holybro X500 v2 kit](https://holybro.com/products/px4-development-kit-x500-v2) (ships with PX4 firmware; the Pixhawk 6C also runs ArduPilot), [Holybro M10 GPS](https://holybro.com/products/m10-gps), [SIYI A8 mini launch price](https://discuss.ardupilot.org/t/siyi-a8-mini-4k-ai-mini-zoom-gimbal-camera-ai-identify-tracking-4k-1-1-7-inch-8mp-sony-sensor-6x-zoom/92133), [Doodle Labs radio modules at DigiKey](https://www.digikey.co.uk/en/products/detail/doodle-labs/RM-915-2J-XMC/25325200) (£1,074 before VAT; other models about €1,200–1,300), [a 4S 5000 mAh LiPo](https://www.motionrc.com/collections/custom-collection-bhsb000/products/admiral-pro-5000mah-4s-14-8v-60c-lipo-battery-with-ec5-connector-epr50004pro), [USD to INR in December 2026](https://www.poundsterlinglive.com/data/currencies/usd-pairs/USDINR-exchange-rate/history/2026); Raspberry Pi 5 and Jetson dollar prices as in [Hardware](hardware.html#compute).

## Drone and hardware words {#hw-words}

| Word | What it is, in one line |
|---|---|
| **Pixhawk** | The flight-controller board on a real drone; runs ArduPilot |
| **ArduPilot / ArduCopter** | Open-source autopilot; keeps the drone stable and follows targets. ArduCopter is the multirotor version |
| **SITL** | Software in the loop: the real ArduPilot code running on a PC; uavsim uses it |
| **Gazebo** | The physics and camera simulator uavsim flies the Iris in |
| **Iris** | The 3DR quadcopter model both uavsim and ArduPilot use as reference |
| **MAVLink** | The message protocol between ground software or a companion computer and the autopilot |
| **GUIDED mode** | The autopilot takes position or velocity targets from outside; how our code flies the drones |
| **RTL** | Return to launch. We refuse it: in uavsim "home" is the forest centre, so it would cross the line |
| **EKF3** | ArduPilot's filter that fuses IMU, GPS, compass and barometer into one position estimate |
| **IMU / ESC** | Gyro and accelerometer (fastest sensor) / the board that drives each motor |
| **Failsafe** | What the autopilot does on its own when something fails, e.g. lost GCS heartbeat (`FS_GCS_TIMEOUT`, default 5 s) |
| **Companion computer** | Runs our code on the drone and talks MAVLink to the Pixhawk |
| **Raspberry Pi 5** | Light, low-power companion; enough for ArUco (classical image processing) |
| **Jetson Orin Nano** | NVIDIA board with a GPU; needed for a learned people detector. More weight and power, so less flight time |
| **ROS 2** | Robot middleware; camera frames reach our code over it |
| **Mesh radio** | Each radio relays for the others; what our relay line needs (e.g. Doodle Labs class) |
| **LoRa** | Long-range but only about 0.3–27 kbit/s: fine for short reports, too slow for images |
| **RTK GPS** | Corrected GPS, centimetre-level instead of metres |
| **Gimbal** | Holds the camera pointing straight down while the drone tilts |
| **ArUco** | Square black-and-white markers the organisers use as "sites"; decoded with OpenCV |
| **On real hardware** | A trained detector (YOLO-style), RGB plus thermal, trained on HERIDAL or WiSARD; an operator confirms each alarm. See [detecting people](hardware.html#detector) |

## System words {#sys-words}

| Word | One line |
|---|---|
| **uavsim / twin** | The organisers' simulator (ArduPilot SITL + Gazebo) / our own fast simulator running the same code |
| **Truth boundary** | A drone knows only its camera, telemetry, the radio and the manifest; tests fail if code reads ground truth |
| **Gate relay** | Slot 1, fixed beside the GCS; the line turns about it |
| **Clock-slot conveyor** | Each drone computes its slot from GPS time and the roster: no message needed |
| **Hand-over period** | Time between conveyor steps: 90.85 s in the judged setting |
| **Bridge / spare** | A spare drone sent to fill the gap a lost drone leaves |
| **ETX** | Expected transmissions per link; routes minimise the sum |
| **Store-and-forward** | A find waits on board until a route home exists |
| **CPA / RVO** | Closest point of approach (checked 6 s ahead) / reciprocal velocity obstacle (each drone takes half the avoiding) |
| **Layers** | Search at 20 m, return at 45 m, so a drone flying home never crosses the line's layer |
| **Geofence** | The L-shaped allowed area; 2 m margin planned, 1 m enforced |

## India in three lines {#india}

- **Drone Rules, 2021** (25 Aug 2021), run through **Digital Sky**. Categories by weight: nano up to 250 g, micro to 2 kg, small to 25 kg.
- **Airspace map:** green up to 400 ft (120 m), no permission; yellow needs air traffic control clearance; red needs Central Government permission. Our layers (20 m, 45 m) are well under 120 m.
- **BVLOS** is not routine: 20 consortia got experimental exemptions in 2021, and DGCA is preparing a framework. We'd test within line of sight first. Details: [Regulation](regulation.html).

## The hardest questions, one line each {#hard}

| Question | Answer in one line |
|---|---|
| [Is it hard-coded?](qa.html#q-hardcode) | No: every world value is read at run time, a test fails the build if one is typed in. Flight (b): we changed the .yaml and the line re-sized itself (9 slots at T_MAX 15, 14 at R_COMM 50) |
| [Do drones read ground truth?](qa.html#q-fair) | No: camera, telemetry, radio and manifest only; an audit test fails the build otherwise |
| [Why only 9 of 10?](qa.html#q-nine) | Marker 2 appeared just behind the sweep; a coverage-timing miss, nothing lost on the radio |
| [Why 8 of 10 at R_COMM 50?](qa.html#q-rcomm50) | Half the range, half the forest under the line; two markers never passed under a camera. 10 of 10 in the twin |
| [What if the GCS dies?](qa.html#q-central) | The line keeps turning on its clock and finds wait on board; we flew a 90 s outage with a hand-over during it |
| [Why not CBBA?](qa.html#q-cbba) | Consensus needs the radio, which is what gets attacked; our turns need no message |
| [A line is fragile](qa.html#q-line) | In topology yes; robust in time: detect, bridge, finds wait. Routes back in 82.2 s, no report lost |
| [Six flights isn't statistics](qa.html#q-stats) | Agreed; each uavsim flight takes about 10 h. The 75-flight twin sweep gives the repetitions |
| [Why trust the twin?](qa.html#q-twin) | Same code, modelled aircraft; used for many seeds; 7 of 11 quantities agree with uavsim; uavsim proves the rest |
| [How would it work on real drones?](qa.html#q-hardware) | Only the backend changes: Pixhawk + companion computer + mesh radio. First job: measure the radio |
| [How would you detect people?](qa.html#q-detector) | Trained detector, RGB + thermal, on a Jetson; an operator confirms; the camera's footprint goes back into the line design |
| [Is it legal in India?](qa.html#q-dgca) | Within line of sight in a green zone, yes; the full BVLOS mission needs specific permission |
