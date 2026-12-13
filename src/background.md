# 6. Background a judge assumes

<p class="lead">The textbook knowledge behind the talk, at the level a professor in guidance, control or networking expects you to have without looking it up. Each section ends with how C-DAWN uses the idea and a question you might be asked. Where a number is ours, the simulator is named.</p>

::: note In plain words
The standard pieces a drone-systems jury takes for granted: how software talks to a drone (MAVLink), the modes a flight controller flies in, how the simulator works (SITL and Gazebo), how markers are found in images (ArUco), and the networking ideas behind the relay (radio range, ETX routing, delay-tolerant delivery). For each, know one or two sentences and how C-DAWN uses it; that is enough.
:::

## MAVLink {#mavlink}

**What it is.** A lightweight binary message protocol between drones, autopilots, companion computers and ground stations. Each message has an id, a source system id and component id, and a fixed set of fields; a checksum protects it. MAVLink 2 adds message signing and extension fields.

**Messages you should know:**

- `HEARTBEAT`: sent about once a second by every system; carries the vehicle type, autopilot and current mode. Missing heartbeats are how a link loss is noticed.
- `COMMAND_LONG` / `COMMAND_ACK`: a command (arm, take off, set mode, point the gimbal) and its acknowledgement.
- `SET_POSITION_TARGET_LOCAL_NED` / `SET_POSITION_TARGET_GLOBAL_INT`: position, velocity or acceleration targets for GUIDED mode.
- `GLOBAL_POSITION_INT`, `LOCAL_POSITION_NED`, `ATTITUDE`: telemetry.
- `SYSTEM_TIME`, `TIMESYNC`: clocks ([MAVLink timesync](https://mavlink.io/en/services/timesync.html)).

**Frames.** NED (north, east, down) is the autopilot's local frame; ROS and the organisers' logs use ENU (east, north, up). Mixing them flips signs and swaps axes.

**In C-DAWN.** The uavsim backend speaks MAVLink to each ArduPilot SITL instance; every command is a safe setpoint in GUIDED mode; RTL modes are refused in the link layer.

::: qa Why not use MAVLink itself as the swarm's radio protocol? {#qb-mav}
MAVLink is a message format, not a network. It defines no multi-hop routing, no store-and-forward and no priorities between finds and telemetry. Our messages ride on our own network layer (ETX routing, per-hop retries, store-and-forward), which is what the communication criterion measures.
:::

## ArduPilot flight modes {#modes}

ArduCopter modes you should be able to name and explain:

| Mode | What it does | Relevance |
|---|---|---|
| STABILIZE | Pilot controls attitude; no position hold | manual flying |
| ALT_HOLD | Holds altitude; pilot controls attitude | manual |
| LOITER | Holds position with GPS | safety pilot fallback |
| AUTO | Flies a stored mission of waypoints | not used: our plan changes in flight |
| GUIDED | Takes targets from a GCS or companion computer over MAVLink | **what C-DAWN uses** |
| RTL | Climbs to a set height and flies straight home, then lands | **refused**: crosses our layers and the apron |
| LAND | Descends and lands where it is | used at the pad |
| BRAKE | Stops as fast as possible and holds | an emergency stop |

**Arming checks.** ArduPilot refuses to arm unless its pre-arm checks pass (GPS fix, EKF healthy, compass, battery). **Failsafes** (radio, GCS, battery, EKF) each trigger a configured action: see [Hardware: failsafes](hardware.html#fc).

## ROS 2 {#ros2}

**What it is.** A middleware for robot software: programs (**nodes**) exchange typed messages over named **topics** (publish/subscribe), call **services** (request/response) and run **actions** (long tasks with feedback). ROS 2 uses DDS underneath, so nodes find each other without a central master.

**Quality of service.** Each topic has a QoS profile: reliable or best-effort, history depth, durability. Camera images are usually best-effort: a late frame is worthless.

**In uavsim and C-DAWN.** Each drone's camera publishes on `/<drone>/gimbal_cam/image_raw` (640 × 480, 10 Hz nominal). Our agent subscribes to its own drone's camera topic only; reading any other topic that carries ground truth would fail our truth-boundary test.

## Gazebo and SITL {#sitl}

- **SITL (software in the loop):** the real autopilot code (ArduPilot) compiled to run on a computer instead of a flight controller, connected to a simulated vehicle. The same parameters, modes, failsafes and MAVLink as on hardware.
- **Gazebo (Harmonic):** a physics and rendering simulator. It supplies the vehicle dynamics to SITL, the world (forest, pads, plates), and rendered camera images.
- **uavsim** (the organisers' tool) combines ArduPilot SITL (Copter 4.7.1), Gazebo Harmonic and ROS 2 Humble for 24 drones and records every drone's pose at 10 Hz in the run archive.
- **Real-time factor.** With 24 drones and rendered cameras, uavsim ran far slower than real time on our hardware: about 10 h of wall time for a 47-minute mission.

::: qa What does SITL prove, and what does it not? {#qb-sitl}
It proves that the autopilot interface, mode logic, flight times, separation under real ArduPilot control, and detection in rendered frames work. It does not prove the radio (uavsim has none: ours is a model), real sensor noise, wind, GPS error or real camera optics. That is why the hardware ladder starts with measuring the radio.
:::

## ArUco markers {#aruco}

**What they are.** Square fiducial markers: a black border around an n × n grid of black and white cells encoding an id from a dictionary chosen so that ids differ by many bits (robust to errors and rotations). Introduced by Garrido-Jurado et al. (Pattern Recognition, 2014).

**Detection pipeline (OpenCV):**

1. Adaptive thresholding of the grey image.
2. Find contours; keep those that approximate a convex quadrilateral of plausible size (`minMarkerPerimeterRate` and others).
3. Remove perspective (homography) to a square; sample the cells.
4. Check the border is black and decode the id against the dictionary, allowing a few bit errors.
5. Refine corners (optional).

**Pose and geolocation.** With the camera model and the drone's pose, the marker's pixel position gives a ray to the ground; at a known height above flat ground it gives a ground position. Our mean geolocation error in uavsim flight (a) was 0.36 m.

**Failure modes:** too few pixels per cell (distance), blur, glare, partial occlusion by trees, and false decodes on small noisy blobs (our one false report: a 6.1 px patch, uavsim second layout).

## Radio basics {#radio}

**Path loss.** Received power falls with distance d as d^(−n). The **path-loss exponent** n is 2 in free space, higher with obstacles and ground reflections (textbook values for cluttered or urban settings are around 3 and above). In decibels: PL(d) = PL(d₀) + 10 n log10(d / d₀).

**SNR.** Signal-to-noise ratio, in dB. Higher SNR, fewer bit errors. Our model sets SNR to 10 dB at the edge (d = R_COMM) and adds 10 n log10(R_COMM / d) inside, with n = 2.2.

**BPSK.** Binary phase-shift keying: one bit per symbol, two phases. Its bit error rate in white noise is 0.5 · erfc(√(Eb/N0)). It is the most robust simple modulation, a conservative choice for a model.

**Packet error rate.** For L bytes with independent bit errors: PER = 1 − (1 − BER)^(8L). Longer packets fail more often, which is why the 16 kB image is sent in 1 kB fragments and the 40 B report goes first.

**Why 100 m?** It is the organisers' R_COMM. Physically, a low-power radio on a small drone can be limited to around that by antenna, power and regulation; real range must be measured ([Hardware: radios](hardware.html#radio)).

**Throughput and latency per hop.** Time to send = header + payload bits / data rate + processing; at 2 Mbit/s a 1 kB fragment takes about 4 ms plus 2 ms processing per hop in our model. A 12-hop report takes tens of milliseconds, well inside the 0.43 s median find-to-GCS measured in uavsim flight (a); the measured figure includes everything between the detection and the GCS logging it, queueing included.

## ETX routing {#etx}

**ETX** (expected transmission count) of a link = 1 / (d_f · d_r), where d_f and d_r are the forward and reverse delivery ratios (De Couto et al., MobiCom 2003). The path metric is the sum over links. Minimum-hop routing picks long, marginal links; ETX picks routes that need fewer transmissions overall, and on their 802.11b testbed gave up to twice the throughput of minimum-hop routing.

**In C-DAWN.** Link ETX = 1 / (1 − PER) for a reference packet, from each radio's own estimate of link BER; Dijkstra from the GCS every tick; per-hop retries.

## Delay-tolerant networking {#dtn}

**Idea.** When an end-to-end path may not exist at any moment, nodes **store** messages, **carry** them while moving, and **forward** them when a contact appears. Fall's DTN architecture (SIGCOMM 2003) defines bundles and custody transfer; **message ferries** (Zhao, Ammar & Zegura, MobiHoc 2004) are nodes that move specifically to carry data.

**In C-DAWN.** A packet out of retries waits at the furthest node it reached; a spare out of range is a data mule that brings its find home. This is why 8 of 55 finds arrived late (86 to 579 s) but none was lost.

## Graphs and connectivity {#graphs}

- **Communication graph:** a node per drone and the GCS; an edge when two are within R_COMM (a **disc graph**).
- **Connected:** a path exists from every node to the GCS. Our "line drone has a route" is connectivity to the GCS for the line's nodes.
- **Algebraic connectivity:** the second-smallest eigenvalue λ₂ of the graph Laplacian L = D − A; λ₂ > 0 exactly when the graph is connected, and larger means better connected. Zavlanos, Egerstedt & Pappas (Proc. IEEE 2011) review controllers that keep λ₂ positive.
- **Cut vertex:** a node whose removal disconnects the graph. In a line every interior node is one, and the gate relay is the worst: that is why losing it cut every route (uavsim flight (c)–(e), recovered in 82.2 s).

::: qa A line is the least robust graph there is. Why choose it? {#qb-line}
Because it spends the fewest drones on reach: 11 drones span about a kilometre at 95 m spacing, and every one of them searches. A meshier formation would cover less ground per drone and still needs drones in range of the GCS. We make the line robust in time instead of in topology: a lost node's position is refilled by a bridge, and store-and-forward covers the gap. The measured cost: routes back in 82.2 s (gate) and 266.6 s (mid-line) in uavsim.
:::

## Coverage path planning {#coverage}

- **Boustrophedon (lawnmower):** sweep parallel lanes one footprint apart; complete coverage of a convex area; the classic baseline (Galceran & Carreras's survey, 2013).
- **Cell decomposition:** split a complex area into cells, cover each with lanes.
- **Multi-UAV:** partition the area among drones, each sweeping its share (Cabreira et al.'s survey, 2019).
- **Dynamic targets:** our sites *appear* over 30 minutes, so one complete pass is not enough: area must be revisited. The rotating line revisits by turning; spares search what the line never reaches.

## Collision avoidance {#avoidance}

- **Velocity obstacle (VO):** the set of own velocities that would lead to a collision within a time horizon, given the other's velocity. Choose a velocity outside it.
- **Reciprocal velocity obstacles (RVO) and ORCA:** both agents take half the responsibility, which removes oscillations; ORCA turns this into a small linear program per agent (van den Berg et al., 2011).
- **Control barrier functions:** keep a safety function h(x) ≥ 0 by solving a quadratic program that minimally modifies a nominal controller (Wang, Ames & Egerstedt, IEEE T-RO 2017).
- **Separation by structure:** assign layers, slots and time so that conflicts do not arise (air traffic control's approach).

**In C-DAWN.** Separation by structure first (slots, layers, one apron move at a time), and a sampled reciprocal velocity-obstacle filter with a 6 s closest-approach horizon and 25 m protection radius as the last line. The planned margin, not the filter, explains why the closest pair stayed between 24.75 and 25.05 m across six uavsim flights.

## Battery endurance {#battery}

A multirotor's endurance falls with weight (hover power grows faster than linearly with mass) and with speed beyond its best-endurance speed. Zeng, Xu & Zhang (IEEE TWC 2019) give a widely used rotary-wing power model: blade-profile, induced and parasite terms as a function of speed. For C-DAWN, T_MAX is a given parameter; the designer turns it into slots and a period.
