# 5. From simulation to hardware

<p class="lead">What would change, part by part, if C-DAWN flew on real drones, and the order in which it would be tested. <b>The team has flown no hardware.</b> Everything below is a set of options and trade-offs for the judges' question "how would this go to real drones?", not a claim about what was built. Vendor figures are the vendors' own, with the source linked; prices are launch prices and will have moved.</p>

::: note In plain words
Nothing in C-DAWN depends on the simulator: only the backend that talks to the drones changes. On a real drone the same code would run on a small companion computer (Raspberry Pi 5 or a Jetson) beside a Pixhawk running ArduPilot, with a mesh radio for the relay links and a downward camera on a gimbal. The shared clock needs only GPS time, which the flight controller already has. The first real job is to measure the radio, because the radio range sets the whole line. We have flown no hardware: say so plainly.
:::

## What slide 17 says {#slide}

<figure class="slide"><img src="img/slides/s17.jpg" alt="Slide 17: hardware transition" loading="lazy"><figcaption>Slide 17: the same autonomy stack on a new backend.</figcaption></figure>

| Part | In uavsim today | On real drones | Remaining work |
|---|---|---|---|
| Flight control | ArduPilot SITL; MAVLink, GUIDED mode | ArduPilot on a Pixhawk-class controller; MAVLink over serial | bench test, props off |
| Camera | Gazebo camera; frames over ROS 2 | RGB camera; frames over ROS 2 | check ArUco reads on printed plates |
| Radio | our radio model, capped at 100 m | a mesh radio | measure range; set R_COMM from it |
| Compute | one agent per drone | a companion computer per drone (Raspberry Pi 5 or Jetson-class) | check frame rate on the board |
| Ground | GCS planner and console | the same software, on a laptop | no change required |

**Already implemented against real interfaces:** MAVLink in GUIDED mode, camera frames over ROS 2, RTL refused in code, every command through the safety filter. The same agent code flew in the twin and in uavsim unchanged.

The **test ladder**, each stage passing before the next:

0. SITL: full 24-drone missions in uavsim (done).
1. Bench: controller and companion computer, propellers off.
2. Measure the radio; set R_COMM from the measurement.
3. One drone: tethered, then free, with a safety pilot.
4. Two or three drones, wide R_SAFE: one rotation.
5. Full conveyor with spares, within visual line of sight.
6. BVLOS only with DGCA authorisation ([Regulation](regulation.html#bvlos)).

::: take
Only the backend changes. The first real job is to measure the radio we modelled, because R_COMM drives the whole line design.
:::

## The software stack on one drone {#stack}

<pre class="diagram">camera ──ROS 2 image topic──▶ agent (companion computer) ──MAVLink over serial──▶ ArduPilot (Pixhawk)
                                  ▲   │                                              │
                       mesh radio ┘   └── safety filter on every setpoint ◀── telemetry┘</pre>

- **Agent** (same code as in uavsim): clock slot, ArUco detection, reporting, routing, safety filter.
- **Backend** (`cdawn/backends/uavsim/` today): turns safe setpoints into MAVLink and telemetry into the agent's own state. A hardware backend would be the same, with a serial link instead of UDP and a real camera node instead of Gazebo's.
- **GCS:** the same planner and console on a laptop, with its own mesh radio.

## Flight controller: Pixhawk-class with ArduPilot {#fc}

**What it is.** A Pixhawk-class board runs the ArduPilot autopilot (the same firmware family, ArduCopter, that uavsim runs as SITL). It does the inner loops: attitude, velocity and position control from IMU, GPS and barometer, fused by its EKF.

**GUIDED mode.** In GUIDED mode the autopilot takes position, velocity or heading targets from a companion computer over MAVLink, for example `SET_POSITION_TARGET_LOCAL_NED`, which sets a target position as an offset from the EKF origin, a velocity, or both ([ArduPilot: Copter commands in Guided mode](https://ardupilot.org/dev/docs/copter-commands-in-guided-mode.html)). C-DAWN already commands uavsim this way.

**Failsafes** are configured by parameters, each with its own action:

- **GCS failsafe:** triggers when no MAVLink heartbeat arrives from the ground station for `FS_GCS_TIMEOUT` (default 5 s); `FS_GCS_ENABLE` 0 disables it ([ArduPilot: GCS failsafe](https://ardupilot.org/copter/docs/gcs-failsafe.html)).
- **Battery failsafe:** `BATT_FS_LOW_ACT` and `BATT_FS_CRT_ACT` set the actions at the low and critical thresholds; the docs suggest RTL then Land as a reasonable setup ([ArduPilot: battery failsafe](https://ardupilot.org/copter/docs/failsafe-battery.html)).
- **EKF failsafe:** triggers when two of the EKF's compass, position or velocity variances exceed `FS_EKF_THRESH` for 1 s ([ArduPilot: EKF failsafe](https://ardupilot.org/copter/docs/ekf-inav-failsafe.html)).

**Why RTL is refused in our code.** RTL flies straight home at its own altitude, ignoring our layers and the one-move-at-a-time apron, so it could cross the line or another lander; in uavsim, "home" is even the forest centre. The backend refuses every RTL mode (`FORBIDDEN_MODE_IDS` in `cdawn/backends/uavsim/link.py`). On hardware the same reasoning applies to failsafe actions: they would be set so that a drone that loses its companion computer or GCS holds or lands where it is rather than flies home across the swarm. That choice, and how it interacts with ArduPilot's own failsafes, is part of stage 1 of the ladder. Our design already has its own answers to the same events: a lost GCS does not stop the clock (flight (c)–(e)); a battery limit is met by construction (the rotation period).

::: qa Our GCS goes silent for 90 s in flight (c). Would the autopilot's GCS failsafe fire? {#qh-gcsfs}
On hardware it depends on which link the autopilot calls its GCS. In our design each autopilot would take its MAVLink commands and heartbeats from the companion computer on board, which keeps sending; the mission GCS is a separate process reached over the mesh. So an outage of the mission GCS would not trip ArduPilot's GCS failsafe unless it were wired that way. This is a configuration choice to make and test at stage 1, not something we have flown.
:::

## Companion computer: Raspberry Pi 5 or Jetson {#compute}

The agent's heaviest job is ArUco detection on camera frames, plus routing and the safety filter. ArUco detection is classical image processing (thresholding, contours, decoding); it does not need a neural network accelerator.

| | Raspberry Pi 5 | NVIDIA Jetson Orin Nano (Super dev kit) |
|---|---|---|
| CPU | Broadcom BCM2712, 4 × Cortex-A76 at 2.4 GHz | Arm CPU and an NVIDIA GPU on one module |
| AI compute | none dedicated | up to 67 TOPS (sparse INT8), 33 TOPS dense |
| Power | official 27 W USB-C supply (5.1 V, up to 5 A) | 7, 15 or 25 W modes |
| Cameras | 2 × 4-lane MIPI CSI/DSI | MIPI CSI |
| Launch price | $80 for 8 GB (2023) | $249 for the dev kit (December 2024) |
| Sources | [Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/) | [NVIDIA blog](https://developer.nvidia.com/blog/nvidia-jetson-orin-nano-developer-kit-gets-a-super-boost/) |

**Trade-off.** For ArUco at our camera's size (640 × 480 in uavsim) and ~10 frames a second, a Pi 5 class CPU is the lighter, cheaper, lower-power choice; the remaining work on slide 17 is to measure the frame rate on the board. A Jetson earns its weight and power only if a learned detector is added (for example to find survivors without plates), which the competition does not require. Every watt on the companion computer comes out of the 20-minute battery, which the line designer would see as a lower T_MAX.

## Camera, gimbal and ArUco plates {#camera}

**In uavsim** each Iris has a gimbal camera: 640 × 480, horizontal field of view 2.0 rad (about 115°), 10 Hz nominal, pointed straight down. At 20 m its footprint reaches 31.1 m either side of the drone (20 × tan(1.0)).

**Plate size against altitude.** The image covers about 2 × 20 × tan(1.0) ≈ 62 m across 640 pixels at 20 m, so roughly 10 pixels per metre (our arithmetic from the uavsim camera). Real decodes in our flights measured 9.3 to 23.8 px across; the one false report was a 6.1 px patch. A real system would pick plate size so that a plate spans comfortably more pixels than the smallest real decode at search height, and reject anything smaller: that is also the known fix for our false report.

**OpenCV's detector** has a minimum contour size relative to the image: `minMarkerPerimeterRate`, default 0.03 of the image's larger dimension ([OpenCV DetectorParameters](https://docs.opencv.org/4.6.0/d1/dcd/structcv_1_1aruco_1_1DetectorParameters.html)). At 640 px that is a perimeter of about 19 px, a side of about 5 px (our arithmetic), small enough to let a 6 px speck through. Raising it is one way to apply the fix.

**Real-world issues to test on printed plates:**

- **Lighting:** glare on a glossy plate and hard shadows from trees break thresholding; matte plates and adaptive thresholding help.
- **Motion blur:** at search speed with a short exposure the blur is small; a fixed exposure in bright light keeps it so. This must be measured on the real camera.
- **Gimbal:** a gimbal keeps the camera pointing down while the drone tilts; without one, the footprint shifts with every manoeuvre.
- **Geolocation:** our reports place sites to 0.36 m mean error in flight (a) using the drone's pose and the camera model; on hardware GPS error (metres) would dominate.

## Beyond ArUco: detecting real people {#detector}

ArUco plates are the organisers' stand-in for a site. A real search looks for people, and the plates would go. In C-DAWN detection is one step, "camera frame in, detection and position out" (`detect.py`); swapping it changes nothing in the line, the conveyor, the radio or the safety filter.

**How it is done in practice:**

- **A trained detector on board.** A convolutional object detector (YOLO-style is common) runs on the companion computer, which is where a Jetson-class board earns its weight (see [compute](#compute)). It is trained on aerial search-and-rescue imagery such as **HERIDAL**, drone images of people in Mediterranean terrain ([Božić-Štulić, Marušić & Gotovac, IJCV 2019](https://link.springer.com/doi/10.1007/s11263-019-01177-1)), or **WiSARD**, labelled visual and thermal images from drone flights over wilderness in different seasons and light ([Broyles, Hayner & Leung, IROS 2022](https://arxiv.org/abs/2309.04453)).
- **Thermal beside RGB.** In a forest the canopy hides people from a colour camera; body heat shows through gaps better. The strongest published forest result combines thermal images taken from many positions, so that the trees blur out: classification runs on board, only detections are sent, and the drone found 38 of 42 hidden people in 17 field experiments ([Schedl, Kurmi & Bimber, *Science Robotics* 2021](https://doi.org/10.1126/scirobotics.abg1188)).
- **A person confirms each alarm.** Detectors raise false alarms: the HERIDAL paper's own method reported an 88.9 % detection rate at 34.8 % precision, so most of its alarms were false. Fielded systems therefore send an image crop and let an operator at the ground station confirm. C-DAWN already sends the image to the GCS within the 10 s rule, so the confirmation step fits without a change.

**What it does to our design.** The uavsim camera gives about 10 pixels per metre at 20 m (see [above](#camera)). A person seen from above is about half a metre across, so roughly 5 pixels: too few for a detector (our arithmetic). A real build needs a higher-resolution camera (a 3840-pixel-wide sensor at the same field of view gives about 60 pixels per metre, a person about 30 pixels), a narrower lens, or a lower search layer. A narrower lens or lower layer shrinks the strip each drone sees, and the line designer plans around that strip, so **the camera choice feeds the line design** the same way the radio range does. Sending crops, not full frames, keeps the radio load low.

::: take
ArUco is a placeholder for the target, not for the system. Swap the detector, add thermal, keep a person in the loop for confirmation, and re-run the line designer with the real camera's footprint.
:::

## Mesh radios {#radio}

Our radio model has a hard edge at R_COMM, BPSK bit errors inside it, 2 Mbit/s, and 4 retries per hop. A real radio replaces it. Three classes:

| Class | Example | Data rate | Fit for C-DAWN |
|---|---|---|---|
| Long-range, low-rate | LoRa | about 0.3 to 27 kbit/s depending on spreading factor ([LoRa overview](https://en.wikipedia.org/wiki/LoRa)) | Telemetry and reports only. A 16 kB image is 131 kbit: about 5 s per hop at 27 kbit/s before any overhead, so it cannot cross 12 hops in 10 s (our arithmetic) |
| Wi-Fi mesh | 802.11s or a routing daemon on ordinary Wi-Fi cards | megabits per second | Cheap and fast; range and interference must be measured; latency grows with contention |
| Dedicated UAV mesh (MANET) radios | for example Doodle Labs Mesh Rider | vendor: up to 80 Mbit/s on a 20 MHz channel; Nano² module 48.3 g ([Doodle Labs](https://www.unmannedsystemstechnology.com/company/doodle-labs/nano%c2%b2-mesh-rider-radio/)) | Built for this; self-forming, self-healing routing; heavier and costlier; vendor figures, not independent tests |

**How R_COMM would be set from a real radio** (stage 2 of the ladder):

1. Fly two drones apart in steps along a line at search height, logging packet delivery, signal strength and throughput at each distance.
2. Take R_COMM as the largest distance at which delivery stays above a chosen threshold (for example 99 % for our report size) with margin for fading.
3. Fit our model's two parameters, the SNR at the edge and the path-loss exponent, to the measured curve, or replace the model with the measured table.
4. Feed R_COMM to the line designer: everything else (slots, spacing, period, fleet) follows.

**Real links are not discs.** Terrain, trees, antenna orientation and other users' interference make range uneven. ETX routing and per-link BER estimation already adapt to links that are worse than expected; the line's 5 % margin below R_COMM is thin for real radios, and a measured, more conservative spacing (the designer already tries 0.80 first) would be safer.

## Batteries and swap stations {#batteries}

Our design assumes a 90 s battery swap on the drone's own pad. On hardware that is either:

- **Manual swaps** by ground crew: realistic for testing, slower and labour-heavy at 14 drones rotating every 91 s;
- **Automatic swap stations:** shown in research, for example a dual-drum station that swaps and charges batteries for several UAVs in a persistent surveillance mission (Toksoz et al., AIAA Infotech 2011, doi 10.2514/6.2011-1405; see [Literature](prior-art.html#persistent)).

Either way the designer only needs the swap time and the endurance as inputs. Real batteries also lose capacity with cold, age and load; T_MAX should be measured on the real airframe with the real payload, with the reserve the designer already keeps (20 s landing reserve).

## Time synchronisation for the shared clock {#time}

The rotation runs on a clock every drone computes from GPS time, so drones must agree on time.

- **What GPS gives.** ArduPilot sets the flight controller's time from GPS by default; the source is chosen with `BRD_RTC_TYPES`. Flight controller and companion computer can be synchronised with MAVLink's `SYSTEM_TIME` and `TIMESYNC` messages ([ArduPilot: clock synchronisation](https://ardupilot.org/dev/docs/ros-timesync.html); [MAVLink timesync](https://mavlink.io/en/services/timesync.html)).
- **How good it must be.** Steps are 74 to 91 s apart and a slide takes seconds; an error of a few hundred milliseconds between drones moves a slot by at most a few metres at search speed, inside the 5 m planning buffer. Users report offsets of up to about 100 ms, and in one case 1.3 s, between flight-controller time and other clocks (ArduPilot forum reports, not official figures), so the offset must be measured on the bench (stage 1).
- **If needed:** a GPS receiver's pulse-per-second (PPS) output can discipline the companion computer's clock (for example with chrony). ArduPilot's documentation does not cover this for companion computers; it would be our own setup.

## Weight, power and cost {#budget}

Every gram and watt added comes out of endurance, and endurance sets T_MAX, which the designer turns into fewer slots and a smaller covered share (compare 69 % at T_MAX 20 with 51 % at T_MAX 15 in uavsim). Rough ordering, cheapest and lightest first:

| Choice | Lighter / cheaper | Heavier / costlier |
|---|---|---|
| Compute | Raspberry Pi 5 ($80, ≤ 27 W supply) | Jetson Orin Nano ($249 dev kit, 7–25 W) |
| Radio | Wi-Fi mesh on commodity cards | dedicated mesh radio (48 g and up, vendor) |
| Camera | fixed down-facing camera | stabilised gimbal |
| Batteries | manual swaps | automatic swap station |

We have not built, weighed or priced a full drone. If asked, say so, and say what decides it: the measured radio range and the measured endurance with the payload. A rough list-price estimate per drone, part by part (about ₹2.3–3 lakh, half of it the mesh radio), is in the [Last look](lastlook.html#parts).

## Questions to expect {#q}

::: qa What breaks first on real hardware? {#qh-first}
The radio. Real links fade and vary with terrain and antennas, so R_COMM must be measured, not assumed; that is stage 2 of the ladder. Next: GPS and wind error against the 25 m planning separation, and the detector on real plates in real light.
:::

::: qa Why not test with real drones before the finale? {#qh-why}
The competition is judged in uavsim, and flying a swarm needs drones, a test site and, beyond line of sight, DGCA authorisation. We used our time to make every simulated result reproducible from the submitted code. The ladder on slide 17 is what we would do next.
:::

::: qa How many drones for a first real test? {#qh-count}
Stage 4 of the ladder: two or three, with wide R_SAFE, flying one rotation within line of sight. The conveyor's logic shows with three drones: one at the gate, one at the tip leaving, one entering.
:::

::: qa Would your safety filter work with GPS error? {#qh-gps}
It works on positions the drones report over the radio, so GPS error enters as position error. The 5 m buffer above R_SAFE absorbs metres; if measured GPS and wind error were larger, the buffer is one parameter in the scenario file, and the designer would widen the spacing to keep it. This has not been tested on hardware.
:::
