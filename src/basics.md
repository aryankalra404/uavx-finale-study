# 0. Drones from zero

<p class="lead">The minimum about drones themselves that you need before the rest of the book makes sense. The jury are drone people: a shaky answer here costs more than any missing number. Thirty minutes. General facts follow the ArduPilot documentation; facts about the simulated drone come from the organisers' uavsim files.</p>

::: note In plain words
A quadcopter is four propellers held level by a small computer, the flight controller. The flight controller (ArduPilot, on a Pixhawk in a real drone) keeps it stable and flies it to a target point or at a target velocity. Our software never touches the motors: it decides the targets for every drone, checks each one for safety, and sends it over MAVLink.
:::

## How a quadcopter flies {#fly}

- Four fixed-pitch propellers, each on its own motor, push air down. Two spin clockwise and two anticlockwise, so their twisting forces cancel.
- **Hover:** total thrust equals weight. **Climb:** more thrust on all four. **Move sideways:** more thrust on one side, so the drone leans, and the leaning thrust pushes it sideways. **Turn (yaw):** speed up one diagonal pair and slow the other.
- So a multirotor controls only its thrust and its lean. Every horizontal move is "lean, then accelerate", and every stop is "lean the other way first". It cannot stop instantly. In uavsim, ArduCopter took 2.25–3.0 s to reach 90 % of a 5 m/s velocity step (our measurement). That is why C-DAWN plans separation ahead, over a 6 s horizon, instead of reacting at the last moment.
- On its own a quadcopter is unstable: without a computer correcting it hundreds of times a second it would flip. That computer is the flight controller.

<figure class="dg"><div class="dgrow"><svg viewBox="0 0 420 330" role="img" aria-label="Quadcopter seen from above: X frame, four motors and propellers, ESCs, flight controller"><defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ahf"/></marker></defs><text x="210" y="18" class="tc ttl">Seen from above</text><path d="M210,30 L210,48" class="arw" marker-end="url(#ah)"/><text x="222" y="44" class="sm">front</text><line x1="110" y1="90" x2="310" y2="250" class="arm"/><line x1="310" y1="90" x2="110" y2="250" class="arm"/><circle cx="110" cy="90" r="44" class="prop"/><circle cx="110" cy="90" r="11" class="mot"/><path d="M80,68 A37,37 0 0,1 140,68" class="arw" marker-end="url(#ah)"/><text x="110" y="121" class="tc sm b">CW</text><circle cx="310" cy="90" r="44" class="prop"/><circle cx="310" cy="90" r="11" class="mot"/><path d="M340,68 A37,37 0 0,0 280,68" class="arw" marker-end="url(#ah)"/><text x="310" y="121" class="tc sm b">CCW</text><circle cx="110" cy="250" r="44" class="prop"/><circle cx="110" cy="250" r="11" class="mot"/><path d="M140,228 A37,37 0 0,0 80,228" class="arw" marker-end="url(#ah)"/><text x="110" y="281" class="tc sm b">CCW</text><circle cx="310" cy="250" r="44" class="prop"/><circle cx="310" cy="250" r="11" class="mot"/><path d="M280,228 A37,37 0 0,1 340,228" class="arw" marker-end="url(#ah)"/><text x="310" y="281" class="tc sm b">CW</text><rect x="139" y="116" width="22" height="13" rx="2" class="esc" transform="rotate(38.7 150 122)"/><rect x="259" y="116" width="22" height="13" rx="2" class="esc" transform="rotate(-38.7 270 122)"/><rect x="139" y="212" width="22" height="13" rx="2" class="esc" transform="rotate(-38.7 150 218)"/><rect x="259" y="212" width="22" height="13" rx="2" class="esc" transform="rotate(38.7 270 218)"/><rect x="166" y="145" width="88" height="50" rx="6" class="body"/><text x="210" y="166" class="tc sm b">flight</text><text x="210" y="181" class="tc sm b">controller</text><text x="12" y="160" class="sm">frame</text><text x="12" y="175" class="sm">(X layout)</text><line x1="62" y1="168" x2="140" y2="122" class="lead"/><text x="408" y="164" class="te sm">ESC, one</text><text x="408" y="179" class="te sm">per motor</text><line x1="345" y1="182" x2="278" y2="212" class="lead"/><text x="12" y="316" class="sm">propeller on a motor</text><line x1="80" y1="304" x2="92" y2="286" class="lead"/><text x="408" y="316" class="te sm">2 spin CW, 2 CCW</text></svg><svg viewBox="0 0 420 300" role="img" aria-label="Quadcopter seen from the side: GPS and compass on a mast, radio antenna, flight controller, companion computer, battery, camera on a gimbal"><text x="210" y="18" class="tc ttl">Seen from the side</text><line x1="60" y1="130" x2="360" y2="130" class="arm"/><rect x="52" y="112" width="16" height="18" class="mot"/><rect x="352" y="112" width="16" height="18" class="mot"/><line x1="20" y1="108" x2="100" y2="108" class="propl"/><line x1="320" y1="108" x2="400" y2="108" class="propl"/><rect x="146" y="115" width="128" height="34" rx="5" class="body"/><text x="210" y="136" class="tc sm b">flight controller</text><line x1="210" y1="115" x2="210" y2="72" class="arm"/><rect x="190" y="60" width="40" height="12" rx="3" class="part"/><line x1="174" y1="115" x2="166" y2="74" class="arm"/><circle cx="165" cy="70" r="4" class="part"/><rect x="278" y="120" width="40" height="22" rx="3" class="part"/><rect x="168" y="152" width="84" height="22" rx="3" class="bat"/><text x="210" y="167" class="tc sm inv">battery</text><line x1="210" y1="174" x2="210" y2="188" class="arm"/><rect x="198" y="188" width="24" height="18" rx="4" class="cam"/><path d="M202,206 L160,282 L260,282 L218,206 z" class="cone"/><text x="240" y="40" class="sm">GPS + compass</text><line x1="262" y1="44" x2="226" y2="62" class="lead"/><text x="12" y="40" class="sm">telemetry / mesh</text><text x="12" y="55" class="sm">radio antenna</text><line x1="80" y1="58" x2="160" y2="70" class="lead"/><text x="408" y="176" class="te sm">companion computer</text><text x="408" y="191" class="te sm">(runs our code)</text><line x1="330" y1="168" x2="306" y2="143" class="lead"/><text x="12" y="200" class="sm">camera on a</text><text x="12" y="215" class="sm">3-axis gimbal,</text><text x="12" y="230" class="sm">pointing down</text><line x1="100" y1="212" x2="196" y2="198" class="lead"/><text x="12" y="150" class="sm">IMU + barometer</text><text x="12" y="165" class="sm">inside the FC</text><line x1="112" y1="150" x2="148" y2="138" class="lead"/></svg></div><figcaption>Drawn for this book, not to scale. A quadcopter in X layout: diagonal propellers spin the same way, so the twisting forces cancel. Motor order and directions must match ArduPilot's frame diagram.</figcaption></figure>

## The parts and what each does {#parts}

| Part | What it does | In our case |
|---|---|---|
| Frame | Holds everything; ArduPilot must be told its layout | Iris, X frame (`FRAME_CLASS 1`, `FRAME_TYPE 1`) |
| Motors, ESCs, propellers | ESCs turn the flight controller's commands into motor power; propellers make thrust | uavsim: PWM 1100–1900 to rotor speed |
| Battery (LiPo) | Energy; endurance is how long it lasts at hover power | uavsim: 12.6 V, 5.0 Ah. The competition caps every sortie at T_MAX 20 min |
| Flight controller (Pixhawk running ArduPilot) | Estimates position and tilt; runs the loops that keep the drone stable and follow targets | uavsim runs the real ArduCopter code on a PC (SITL) |
| IMU (gyroscope and accelerometer) | Rotation rate and acceleration; the fastest sensor | uavsim: 1000 Hz |
| GPS, compass, barometer | Position and velocity; heading; altitude | Generated inside SITL in uavsim |
| EKF | Software on the flight controller that fuses all sensors into one best estimate | ArduPilot uses EKF3 |
| Companion computer (Raspberry Pi or Jetson) | Runs higher-level software and talks MAVLink to the flight controller over a serial link | Where C-DAWN's drone code would run on hardware; see [Hardware](hardware.html#compute) |
| Camera and gimbal | The gimbal holds the camera steady, pointing down | uavsim: 640 × 480 RGB, 10 Hz, 3-axis gimbal |
| Telemetry or mesh radio | Carries MAVLink and data to the ground station; a mesh lets drones relay for each other | No radio effects in uavsim: our own radio model decides what gets through |
| Failsafes | What the flight controller does on its own when something fails: low battery, lost link | We forbid RTL (see below) |

## Who does what: flight controller or our code {#layers}

This is the most likely basic question, and the one where a vague answer hurts most.

| Layer | Who | What |
|---|---|---|
| Motors, attitude, "hold this velocity" | ArduPilot | Position loop, then velocity loop, then lean angle, then attitude loop, then motor outputs, many times a second. Also take-off, landing and failsafes |
| "Fly here, at this velocity"; arm, take off, land | Our code, through MAVLink | GUIDED mode: ArduPilot accepts targets sent from outside |
| Which drone goes where and when; safety; who relays | Our code (`cdawn/autonomy/`) | The line, the conveyor, the safety filter, outer search, emergencies |
| Finding sites | Our code | Camera frames, ArUco decoding, position from height and angle |
| Getting data home | Our radio model (`cdawn/comms/`) | Multi-hop mesh, ETX routes, store-and-forward |

<figure class="dg"><div class="flow"><div class="box ours"><b>Our code</b><span>which drone goes where and when · safety checks (<code>SafeSetpoint</code>) · outer search · finding sites from camera frames (ArUco)</span></div><div class="side2"><div class="box"><b>Camera</b><span>frames → our code</span></div><div class="box"><b>Our radio model</b><span>finds and data → ground station (mesh, ETX routes, store-and-forward)</span></div></div><div class="arrow">↓ MAVLink: GUIDED-mode position / velocity targets &nbsp; ↑ telemetry</div><div class="box fc"><b>ArduPilot flight controller</b><span>position loop → target velocity → velocity loop → lean angle → attitude loop · take-off, landing, failsafes</span></div><div class="side2"><div class="box"><b>Sensors</b><span>IMU · GPS · compass · barometer</span></div><div class="box"><b>EKF3</b><span>fuses them into one estimate of position, velocity, attitude → flight controller</span></div></div><div class="arrow">↓ motor outputs, many times a second</div><div class="box"><b>ESCs → motors → propellers</b><span>thrust</span></div></div><figcaption>Drawn for this book. The layers top to bottom: our code sends targets; the flight controller keeps the drone stable while following them.</figcaption></figure>

::: say
ArduPilot keeps each drone stable and makes it follow a position or velocity target. Our software decides what those targets are, for every drone, and checks every one for separation before it is sent.
:::

## GUIDED mode, and why RTL is refused {#guided}

- **GUIDED** is the ArduPilot mode in which the flight controller takes position or velocity targets from a companion computer or ground station, and holds position when it reaches one. C-DAWN's targets change every step (the line turns, the safety filter adjusts each one), so they are streamed in GUIDED rather than uploaded as a fixed waypoint mission in AUTO.
- **RTL** (return to launch) flies the drone home on its own. In uavsim, "home" is the centre of the forest, not the apron, so an RTL would send a drone through the line. The code refuses that mode (`FORBIDDEN_MODE_IDS` in `cdawn/backends/uavsim/link.py`). On real hardware the failsafe actions would be set to Land, or RTL with home set at the apron; see [Hardware](hardware.html#fc).

## How uavsim stands in for a real drone {#sim}

uavsim is the organisers' simulator: the real ArduCopter firmware (SITL) flying a Gazebo model of the 3DR Iris, in lock-step with it.

<figure class="dg"><div class="pairs"><div class="ph">Real drone</div><div class="ph">In uavsim (the organisers' simulator)</div><div class="pl">Frame, motors, propellers</div><div class="pr">Gazebo model <code>iris_with_standoffs</code> (3DR Iris), 1.5 kg</div><div class="pl">ESCs</div><div class="pr"><code>ArduPilotPlugin</code>: PWM 1100–1900 → rotor speed</div><div class="pl">Flight controller</div><div class="pr">ArduPilot SITL: the real ArduCopter firmware on a PC, in lock-step with Gazebo</div><div class="pl">IMU</div><div class="pr">Gazebo IMU sensor, 1000 Hz</div><div class="pl">GPS, compass, barometer</div><div class="pr">not Gazebo sensors: generated inside SITL</div><div class="pl">Battery</div><div class="pr">SITL battery, 12.6 V, 5.0 Ah, plus our own T_MAX battery model</div><div class="pl">Camera and gimbal</div><div class="pr">Gazebo camera on a 3-axis gimbal, 640 × 480, 10 Hz, to ROS 2</div><div class="pl">Telemetry link</div><div class="pr">MAVLink 2 over local ports, no radio effects</div><div class="pl">Mesh radio</div><div class="pr">none in uavsim: our radio model (<code>network.py</code>)</div></div><figcaption>Drawn for this book. Each part of a real drone and what stands in for it in uavsim.</figcaption></figure>

**What uavsim does not model**, as far as its files show: wind, GPS error, radio range or interference, and realistic battery sag. That is why C-DAWN brings its own radio model into the loop, and why "how would this behave with real radios?" is a fair question (answer in [Hardware](hardware.html#radio) and [Limitations](limits.html#evidence)).

**The twin** is our own fast simulator. It replaces all of the above with a simple motion model fitted to uavsim (mass 1.6 kg, top speed 10 m/s, acceleration 2.25 m/s², response time 0.065 s, delay 0.55 s; `scenarios/forest_1km.yaml`) and runs the same C-DAWN code, so that hundreds of flights take hours instead of weeks. Results from it are always labelled "twin".

## Questions a judge may ask here {#q}

::: qa What does ArduPilot do, and what does your code do? {#qb-split}
ArduPilot keeps each drone stable and follows targets; it also does take-off, landing and failsafes. Our code decides every drone's target, checks separation and the geofence before sending it, and handles search, relaying and recovery. We never command motors.
:::

::: qa Why can't your drones just stop when two get close? {#qb-stop}
A multirotor has to lean the other way to stop. In uavsim, reaching 90 % of a 5 m/s velocity change took 2.25–3.0 s. So the safety filter looks 6 s ahead and changes a velocity before the closest approach, instead of braking at the limit.
:::

::: qa What is the EKF? {#qb-ekf}
The extended Kalman filter on the flight controller. It fuses IMU, GPS, compass and barometer into one estimate of position, velocity and attitude. ArduPilot uses EKF3. If the estimate degrades, ArduPilot's EKF failsafe acts on its own.
:::

::: qa Why GUIDED and not an AUTO waypoint mission? {#qb-guided}
Our targets change continuously: the line turns on a clock, slots shift at each hand-over, and the safety filter adjusts every target. GUIDED takes streamed targets; AUTO flies a fixed uploaded list.
:::

::: qa Why did you forbid RTL? {#qb-rtl}
In uavsim, "home" is the forest centre, so RTL would fly a drone through the line. Our code refuses the mode. On hardware we would set home at the apron or make the failsafe action Land.
:::
