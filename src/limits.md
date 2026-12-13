# 10. Limitations and future work

<p class="lead">What still goes wrong, how often, why, and what we would do about it. This is slide 18 in full. All counts are across the six <b>uavsim</b> finale flights on the submitted code. The mitigations are proposals: <b>none of them is in the code the judges see</b>.</p>

::: note In plain words
Saying our weaknesses first is a strength: the jury trusts the rest more. Know each one, how often it happened, why, and what we would change. Never hide a miss; explain it.
:::

<figure class="slide"><img src="img/slides/s18.jpg" alt="Slide 18: limitations" loading="lazy"><figcaption>Slide 18.</figcaption></figure>

**Top line:** 55 of 60 sites found; 47 of 55 finds at the GCS within 10 s; 0 safety limits crossed.

| Limitation | Frequency | Cause | Proposed mitigation |
|---|---|---|---|
| Site appears just behind the sweep | 2 of 60: the same site, in 2 flights | appears at 29.5 min in a corner the line has just swept | spares that also search behind the line |
| Reduced coverage at half radio range | 2 of 60, both at R_COMM 50 m | the shorter line covers half the forest; neither site was ever under a camera | plan spare paths over what the line cannot reach |
| Delayed delivery | 8 of 55 finds, 86–579 s after detection | found by a spare outside radio range; the image is carried home | a spare that finds a site heads for the line first |
| Isolated false detection | 1 in 6 flights | a 6-pixel speck read as marker 7; the real marker 7 then dropped as a duplicate | fix identified; excluded, because all results use the submitted code |
| Slow line recovery after a loss | 82.2 s at the gate, 266.6 s mid-line | spares launch one at a time; the line moves in whole steps | launch the bridge and the replacement together |

The five missed sites: 2 behind the sweep, 2 never under a camera at R_COMM 50 m, 1 dropped after the false report.

## Site appears behind the sweep {#behind}

Marker 2 on the hand-in layout appears at 1771.8 s in the south-west corner, which the line has just swept; with the judged settings no drone passes over it again before the end. Flights whose lines run on different timing (T_MAX 15 at 2079.0 s, R_COMM 50 at 1932.3 s) found it. **What it says about the design:** the line revisits an area only once per sweep; a site that appears just after it has to wait for the next pass or for a spare. **Mitigation:** spares that also search behind the line, weighted toward areas swept longest ago.

## Coverage at half radio range {#rcomm50}

At R_COMM 50 the line is 14 slots of 47.5 m and covers 50 % of the forest (69 % at R_COMM 100). Markers 6 and 7 were never under a camera: closest passes 72.5 m and 31.6 m against a 31.1 m footprint. **Mitigation:** plan spare search paths over exactly what the line cannot reach, instead of the general outer search.

## Late finds {#late}

Eight of 55 finds reached the GCS 86 to 579 s after detection; the largest was marker 7 in the T_MAX 15 flight (579.4 s). All were found by spares out of radio range, which carry the find home (store-and-forward), so none was lost. **Mitigation:** a spare that finds a site heads for the line first, so the find enters the relay chain as soon as possible, then resumes its search.

## False detection {#false}

On the second layout, flight (a): "marker 7" at 418.3 s from gimbal_1, a 6.1 px patch at pixel row 11, near the top of the image; real decodes in our flights measured 9.3 to 23.8 px. The GCS then treated the real marker 7 as a duplicate. First false report in 19 uavsim flights. **Fix (identified, not flown):** reject decodes smaller than the smallest real marker seen; equivalently raise OpenCV's minimum marker size. A judge may ask why it is not fixed: because the guidelines judge the submitted code, and results that cannot be reproduced are not scored.

## Slow line recovery {#recovery}

After the gate relay was lost: bridge ordered 11.9 s later, launched about 35 s after the loss, every line drone routed at 82.2 s. After a mid-line loss no spare was free for 80 s, so routes came back after 266.6 s (331.0 s on the second layout). **Mitigation:** launch the bridge and the replacement together; or hold one spare airborne near the gate, at a cost in battery.

## Emergency response time {#emergency}

298.1 s from the operator's mark to the first drone within 20 m (uavsim (c)–(e)). Not on slide 18, but a judge may call it slow. A spare is sent only when its checked route beats the line, so it is never fast. **Mitigation:** a spare held airborne and ready.

## What the evidence does not show {#evidence}

Say these plainly if asked.

- **One uavsim flight per case.** Each 1 km flight takes about 10 hours; the repetitions are in the twin (155 flights across Stage 2 and the finale, no hard-constraint event).
- **The radio is a model.** uavsim has none. Communication results measure our model, stated openly.
- **No hardware.** The sim-to-hardware path is a plan ([Hardware](hardware.html)).
- **R_SAFE 15 in uavsim on the submitted code** has not been flown (as of this book); the twin keeps 20.01 m over 5 seeds. The earlier uavsim breach at R_SAFE 15 (Q4, 12.79 m) was on older code.
- **Detection of unannounced failures** in the finale flights: the switch-offs were commanded through our panel, so detection was immediate. Silence-based detection exists and was flown before the hand-in (no false loss alarm in the uavsim flights listed in the Stage 2 report), but the "0.2 s" is not its speed.
- **Operator takeover** was not demonstrated.

## Future work {#future}

In priority order, by the organisers' weights:

1. **Mission completion (25 %):** behind-the-line search by spares; targeted spare paths over the uncovered share.
2. **Communication (25 %):** spares that return finds to the line first; measure a real radio and fit the model.
3. **Relay & roles (20 %):** joint bridge and replacement launches.
4. **Fault recovery (15 %):** one airborne standby spare; faster silent-failure detection where links are good.
5. **Safety (10 %):** fly R_SAFE 15 in uavsim on the current code; hardware ladder stages 1–4.
6. **Detection:** minimum marker size, then real plates in real light.
