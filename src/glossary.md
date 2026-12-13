# 11. Glossary

<p class="lead">Every term, abbreviation and code name used in the deck and this book, alphabetically. Search (<kbd>/</kbd>) finds them too.</p>

| Term | Meaning |
|---|---|
| **AGL** | Above ground level. Search layer 20 m AGL, return layer 45 m AGL. |
| **Apron** | The take-off and landing area beside the GCS, x ∈ [−630, −600], y ∈ [−21, 21] m; 24 pads 6 m apart. One vertical move at a time. |
| **ArduPilot / ArduCopter** | Open-source autopilot firmware; ArduCopter is its multirotor version. uavsim runs it as SITL (Copter 4.7.1). |
| **ArUco** | Square fiducial markers with an id; the sites carry ArUco plates. |
| **Archive** | The organisers' run record `hackatoons_<UTC>.tar.gz`, holding every drone's pose at 10 Hz. Submitted unmodified. |
| **BER** | Bit error rate. |
| **BPSK** | Binary phase-shift keying, the modulation in our radio model. |
| **Bridge** | A spare sent to fly a lost drone's slot, one separation above the search layer, until the hole leaves the line. |
| **`bridge_none`** | Log event: a bridge was needed but no spare was free; retried. |
| **BVLOS** | Beyond visual line of sight. Needs specific permission in India. |
| **c68721a** | The submitted code, tag `stage2-submission`. Every finale flight ran it. |
| **CBBA** | Consensus-based bundle algorithm (Choi, Brunet & How 2009): decentralised task allocation by auction and consensus. |
| **Clock slot** | Where a drone must be at time t, computed from GPS time and its roster entry alone. |
| **Conveyor step / hand-over** | Fresh drone enters slot 1, every drone moves out one slot, the tip drone goes home. 31 on the clock + 1 after a loss = 32 in flight (c)–(e). |
| **CPA** | Closest point of approach; the safety filter predicts it 6 s ahead. |
| **Designer** | The line designer in `formation.py`: slots, spacing, period and fleet from the live parameters. |
| **DGCA** | Directorate General of Civil Aviation, India's aviation regulator. |
| **Digital Sky** | DGCA's online single-window platform for drones, including the airspace map. |
| **Downtime (search-line)** | Time any line drone on station had no route to the GCS. 0 s in every uavsim flight without a failure. |
| **DTN** | Delay-tolerant networking: store, carry, forward. |
| **EKF** | Extended Kalman filter: the autopilot's state estimator. |
| **Emergency region** | An area the operator marks; a spare is sent when its route beats the line. |
| **ENU / NED** | East-north-up (ROS, organisers' logs) and north-east-down (autopilot) frames. |
| **ETX** | Expected transmission count of a link, 1 / (1 − PER); routes minimise its sum. |
| **finA, finA2, finCD, finCD2, finB15, finB50** | Row names of the six finale flights in `flights.json`. |
| **`fin_a_b100`** | Flight (a), the Stage 2 scenario on the hand-in layout. |
| **`fin_cdef_s1734`** | The disturbed flight (c)–(e) on the hand-in layout. |
| **`fin_b_tm15_s1734` / `fin_b_r50_s1734`** | Flight (b) with T_MAX 15 min / R_COMM 50 m. |
| **`fin_a_s1702` / `fin_cdef_s1702`** | Flights (a) and (c)–(e) on the second layout (seed 1702828741). |
| **`fleet_needed`** | Drones in the round-robin roster: 14 at judged settings; the rest are spares. |
| **Gate (relay)** | Slot 1, beside the GCS; relays only. Every packet passes through it. |
| **GCS** | Ground control station, at x = −615 m. |
| **Geofence** | The L-shaped allowed area: forest, corridor and apron (organisers' e-mail of 30 Nov). |
| **GUIDED** | ArduPilot mode taking targets from a companion computer over MAVLink. |
| **Homothety** | Scaling about a point. The line shortens near the edge by scaling every slot about the pivot. |
| **`inject_q3r_ab`** | The inject file for the five disturbances in flights (c)–(e). |
| **Layout seed** | The number that fixes where and when the sites appear: 1734979148 (hand-in), 1702828741 (second). |
| **Line drone** | A drone in slots 2–11: searches and relays. |
| **MANET** | Mobile ad hoc network. |
| **Manifest** | The organisers' list of vehicles, pads and world; our only source of world facts. |
| **MAVLink** | Message protocol between autopilots, companion computers and ground stations. |
| **Mule** | A drone carrying data with no route; delivers when back in range. |
| **Packet loss** | 1 − delivered/originated over all packets on our radio model. |
| **PDR** | Packet delivery ratio. |
| **PER** | Packet error rate, 1 − (1 − BER)^(8L). |
| **Period** | Time between conveyor steps: 90.85 s judged, 80.0 s at T_MAX 15, 74.0 s at R_COMM 50. |
| **Pivot** | The point the line turns about: the gate. |
| **PPS** | Pulse per second from a GPS receiver; can discipline a computer's clock. |
| **R_COMM** | Radio range parameter, 100 m judged. |
| **R_SAFE** | Minimum separation, 20 m judged; planning keeps R_SAFE + 5 m. |
| **Roster** | Who launches at each step: vehicles in sysid order, round robin over `fleet_needed`. |
| **ROS 2** | Robot middleware; uavsim serves camera frames over it. |
| **RTL** | Return to launch. Refused in our code. |
| **RVO / ORCA** | Reciprocal velocity obstacles / optimal reciprocal collision avoidance. |
| **Separation buffer** | 5 m added to R_SAFE in planning and in the filter. |
| **SITL** | Software in the loop: real autopilot code on a computer. |
| **Slot** | A position on the line, 1 (gate) to 11 (tip). |
| **SNR** | Signal-to-noise ratio. 10 dB at R_COMM in our model. |
| **Spare** | A drone outside the roster: outer search, bridges, emergencies. 10 of 24 at judged settings. |
| **Store-and-forward** | Keep a packet when there is no route; forward when one appears. |
| **T_MAX** | Battery endurance per sortie, 20 min judged. |
| **Truth boundary** | What a drone may know: own camera, own telemetry, radio, manifest. Enforced by a test. |
| **Twin** | Our own fast simulator: the same GCS, agent, planner and radio code on kinematic aircraft. |
| **uavsim** | The organisers' simulator: ArduPilot SITL + Gazebo Harmonic + ROS 2. |
| **Within 10 s** | A find whose report and complete image reached the GCS within 10 s of detection. |
