# 8. Regulation and safety in India

<p class="lead">What a judge may expect you to know about flying drones legally in India, especially beyond visual line of sight (BVLOS). Every rule here is taken from an official source (the Ministry of Civil Aviation, PIB or DGCA's Digital Sky) or, where marked, from a secondary summary of one. Rules change: in the talk, state only what is on this page, and say "we would check the current rules on Digital Sky" for anything else. <b>Do not quote rule numbers from memory.</b></p>

::: note In plain words
In India, drones are governed by the Drone Rules, 2021, run through the Digital Sky platform. Green zones allow flight up to 400 ft (120 m) without permission; yellow and red zones need permission. BVLOS flight like ours is not routine: it has been allowed through experimental exemptions, and DGCA is preparing a framework. A one-line answer is enough unless a judge presses.
:::

::: warn The one sentence for the talk
"In India, beyond-visual-line-of-sight flight needs specific permission; every step of our test ladder stays within visual line of sight until that is granted."
:::

## The Drone Rules, 2021 {#rules}

The **Drone Rules, 2021** were notified by the Ministry of Civil Aviation (MoCA) on **25 August 2021**, replacing the more restrictive UAS Rules of March 2021 ([PIB, 26 Aug 2021](https://pib.gov.in/PressReleasePage.aspx?PRID=1749154)). Points stated in the PIB release:

- **Fewer approvals:** the number of forms cut from 25 to 5, and types of fee from 72 to 4.
- **Digital Sky** as a single-window online platform for drone management, developed and hosted by DGCA.
- **Airspace map** with green, yellow and red zones (below).
- **Coverage** of drones raised from 300 kg to 500 kg (to include drone taxis).
- **Maximum penalty** under the rules reduced to ₹1 lakh (penalties under other laws are separate).

**Weight categories** (maximum all-up weight including payload), as in the rules and their draft:

| Category | Weight |
|---|---|
| Nano | up to 250 g |
| Micro | more than 250 g, up to 2 kg |
| Small | more than 2 kg, up to 25 kg |
| Medium | more than 25 kg, up to 150 kg |
| Large | more than 150 kg |

Source: the draft Drone Rules 2021 on Digital Sky ([DGCA Digital Sky, draft, 14 Jul 2021](https://digitalsky.dgca.gov.in/assets/files/Draft-DronesRules-2021_Gazette%20version_14-Jul-2021.pdf)) and summaries of the final rules. A quadcopter of the Iris's size (an ArduPilot Iris weighs well over 250 g) would fall above the nano category; check the exact all-up weight of any real build.

## Remote pilots {#pilots}

- Under the 2021 rules, a **remote pilot certificate** is obtained from a DGCA-authorised drone school; the government's 2022 backgrounder says no remote pilot licence is required for nano drones, or for micro drones used non-commercially ([PIB backgrounder, Jan 2022](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2022/jan/doc202212810701.pdf)).
- The **Drone (Amendment) Rules, 2022** (11 February 2022) changed this further: the remote pilot certificate is now issued by an **authorised remote pilot training organisation** (rule 34), and the separate remote pilot licence from DGCA was dropped ([MoCA gazette text](https://www.civilaviation.gov.in/sites/default/files/2023-10/Drone%20%28Amendment%29%20Rules%2C%202022%20dated%2011%20Feb%202022_0.pdf)).

## Digital Sky {#digitalsky}

DGCA's **Digital Sky** platform ([digitalsky.dgca.gov.in](https://digitalsky.dgca.gov.in)) is where drone registration, certificates, permissions and the airspace map live. The PIB release describes it as a business-friendly single-window online system.

## The airspace map: green, yellow, red {#zones}

MoCA released the airspace map for drone operations on **24 September 2021**, on Digital Sky; no login is needed to view it, and operators must check the latest map before every flight because zone boundaries can change ([PIB, 24 Sep 2021](https://pib.gov.in/PressReleasePage.aspx?PRID=1757850)).

| Zone | Meaning | Permission |
|---|---|---|
| **Green** | Airspace up to 400 ft (120 m) above ground not designated red or yellow; and up to 200 ft (60 m) over the area 8 to 12 km from an operational airport's perimeter | No permission needed |
| **Yellow** | Controlled airspace; the yellow zone was reduced from 45 km to 12 km from an airport's perimeter | Clearance from the air traffic control authority (for example the Airports Authority of India or the Indian Air Force) |
| **Red** | No-drone zone | Only with permission from the Central Government |

Sources: PIB releases on the rules and the map (linked above). The 200 ft band between 8 and 12 km is described in the final rules' summaries; the draft treated airspace above 200 ft there as yellow.

::: note How C-DAWN's heights compare
Our search layer is 20 m and the return layer 45 m above ground: both well below the 120 m green-zone ceiling. A real test site would have to be in a green zone, or have the yellow-zone clearance.
:::

## BVLOS {#bvlos}

- **Status.** The liberalised 2021 rules did not open routine BVLOS operation. A parliamentary answer of 9 December 2024 said DGCA had set up a working group to prepare a regulatory framework ([Rajya Sabha answer](https://rsdebate.nic.in/bitstream/123456789/751802/1/PQ_266_09122024_U1468_p190_p192.pdf)).
- **Trials.** On 5 May 2021 MoCA granted 20 consortia, selected from 34 expressions of interest, a conditional exemption for **experimental BVLOS flights**, valid for a year or until further orders; conditions included SOPs for BVLOS operations and for coordinating with ATC and the Indian Air Force, micro or small rotary-wing drones, and no commercial use ([PIB, 5 May 2021](https://pib.gov.in/PressReleasePage.aspx?PRID=1716085)).
- **What that means for us.** A swarm search like C-DAWN is BVLOS by design (the far corner is 1.2 km away). It could be tested only within visual line of sight, or under a specific BVLOS permission or exemption. That is stage 6 of our ladder.

::: qa "Is your system legal to fly in India?" {#qr-legal}
"Within visual line of sight, in a green zone, with registered drones and certified pilots, the test ladder up to stage 5 can be flown under the Drone Rules. The full mission is BVLOS, which needs specific permission; DGCA has granted experimental BVLOS exemptions before, and a regulatory framework is being prepared. We would apply through Digital Sky before any BVLOS flight."
:::

## Safety case: what a regulator would ask {#safety-case}

Not rules, but what any authority (and a professor) would want to see before a swarm flies; map each to what C-DAWN already has.

| Question | C-DAWN's answer |
|---|---|
| How are drones kept apart? | Planned slots and layers with R_SAFE + 5 m; a filter on every setpoint; 0 breaches in six uavsim flights; closest 24.75 m |
| How do they stay inside the area? | Geofence margins 2 m planned, 1 m enforced; 0 drones outside in six uavsim flights |
| What if the link to the ground fails? | The rotation continues on its clock; finds wait on board (90 s GCS outage, uavsim) |
| What if a drone fails? | Its turns pass to a spare; a bridge refills the gap; the line routed again in 82.2 s after losing the gate relay (uavsim) |
| What if a battery runs low? | Every sortie fits T_MAX by construction; longest 1161.5 s of 1200 (uavsim) |
| Can an operator take over? | Not demonstrated in our flights; on hardware, a safety pilot per drone at stages 3–4 |

## Sources {#sources}

- PIB, "Ministry of Civil Aviation notifies liberalised Drone Rules, 2021", 26 Aug 2021: [pib.gov.in PRID 1749154](https://pib.gov.in/PressReleasePage.aspx?PRID=1749154)
- PIB, airspace map release, 24 Sep 2021: [pib.gov.in PRID 1757850](https://pib.gov.in/PressReleasePage.aspx?PRID=1757850)
- PIB, BVLOS experimental exemptions to 20 consortia, 5 May 2021: [pib.gov.in PRID 1716085](https://pib.gov.in/PressReleasePage.aspx?PRID=1716085)
- PIB backgrounder on drones, Jan 2022: [static.pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2022/jan/doc202212810701.pdf)
- Draft Drone Rules 2021 (gazette version), DGCA Digital Sky: [digitalsky.dgca.gov.in](https://digitalsky.dgca.gov.in/assets/files/Draft-DronesRules-2021_Gazette%20version_14-Jul-2021.pdf)
- Drone (Amendment) Rules, 2022, MoCA: [civilaviation.gov.in](https://www.civilaviation.gov.in/sites/default/files/2023-10/Drone%20%28Amendment%29%20Rules%2C%202022%20dated%2011%20Feb%202022_0.pdf)
- Rajya Sabha, answer of 9 Dec 2024 on BVLOS framework: [rsdebate.nic.in](https://rsdebate.nic.in/bitstream/123456789/751802/1/PQ_266_09122024_U1468_p190_p192.pdf)
