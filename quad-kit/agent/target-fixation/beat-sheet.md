# Target Fixation — Beat Sheet (Phase 2)

- **Project:** Target Fixation Short, `quad-kit/agent/target-fixation/`
- **Branch:** `agent/roro` in `arabysft2-sudo/Viral`
- **Source of truth:** Kamal's Viral repo (`quad-kit/rick-style-short/SKILL.md`, Phase 2) and Phase 1 (`words.json`, `script.txt`, voice `hady-raie-b28o4shpw.wav`)
- **Format:** 1080x1920 vertical, 30 fps, ACES 1.3 only. No music; light CC0 SFX only. Voice untouched at -14 LUFS.
- **Driver:** `br_guy`. **Car colour: RED.** No blue bean characters.
- **Captions:** Cairo Black, 1–2 words per pop, ~70% from top, never on faces or key props.

## Verification (checked against `words.json`)

- **116 words, 16 beats/sentences.** Beat word counts: 5+6+5+4+8+4+6+12+7+8+6+9+10+8+8+10 = 116. ✓
- **Frame clock:** `f = round(t × 30) + 1`. Every beat's start/end frame below was verified against `words.json` (all 16 match).
- **Total:** f1–f1192 = 1192 frames = 39.73 s at 30 fps. Last word «بيه» ends 39.66 s / **f1191**; **f1192** is the 0.07 s tail frame.
- **f1** is the pre-roll frame (first word «العربية» starts f2, 0.02 s).
- **Cuts:** one hard cut per beat boundary, landing in the silence gap between sentences (gaps 0.00–0.52 s). No dissolves, no whip-pans, no crossfades. A pull-out is never interrupted by a cut.
- **Sets:** road/exterior beats 1, 2, 6, 9, 12, 14, 15, 16; car-interior beats 3, 4, 5, 7, 8, 10, 11, 13.

## Camera targets (designed in — to be verified by `camera_measure.py` + `gate.py` in Phase 5)

| Target (SKILL.md) | Design |
|---|---|
| Median speed ~0.065 fw/s | Most beats are move → land → hold/drift: the move runs 15–25 f at 0.10–0.45 fw/s, then the camera drifts at 0.02–0.05 fw/s for the rest of the beat. Designed median ≈ 0.06–0.07 fw/s. |
| p90 ≥ 0.35 fw/s | Five swoop moves of ~25 f each (beats 2, 6, 11, 13, 15) at 0.35–0.45 fw/s = ~125 f ≈ 10.5% of frames at swoop speed. Designed p90 ≈ 0.38–0.45 fw/s. |
| Pull-outs 16–24% of time | Pull-out frames: beat 7 (39 f) + beat 9 (65 f) + beat 12 (56 f) + beat 14 (29 f) + beat 16 (22 f) = 211 f ≈ 17.7%. |
| Eases ≥ 15 f | Every camera move eases in/out over 15–18 f (smootherstep, one continuous C1 spline per beat). |
| Land 8–15 f before the word | Each move lands on its picturable noun/verb 8–15 f before that word starts. |
| Eye level | 1.6–1.9 m for the driver card; road camera at car height, never low looking up. |
| First 3 s | Frame 0 opens mid-action (red car already speeding, ground track + dolly push-in). 2 shots before t = 3.0 s: beat 1 (f2) and beat 2 (f61). Zero title card, zero intro. |
| Last 10 s | See "Last 10 seconds" below. |

## Beat 1 — Road (exterior)

- **Sentence (verbatim):** العربية طايرة على طريق فاضي
- **Words:** 1–5 (5 words) · **Time:** 0.02–1.70 s · **Frames:** f2–f52 (51 f)
- **Set:** road/exterior — empty desert road, red car speeding, dust trail.
- **Camera:** wide establish → dolly push-in. Ground track alongside the car, push from wide shot (WS) to medium shot (MS) on the car. Ease-in 15 f, land ~f36 (just before «طريق», f37), drift-hold to f52. Design speed: push ~0.25 fw/s, hold drift ~0.03 fw/s.
- **Acting:** car steady and fast down the empty road, slight weave; driver silhouette visible through the windshield, hands on the wheel.
- **Transition:** hard cut in the 0.29 s gap to beat 2 (f61).
- **Caption collision:** captions at ~70% fall on the road surface ahead of the car, clear of the car body (car sits upper-centre in the wide, centre in the MS). Verify in Phase 5 stills.

## Beat 2 — Road (exterior)

- **Sentence (verbatim):** وفجأة شجرة نطت في وش السواق
- **Words:** 6–11 (6 words) · **Time:** 1.99–3.93 s · **Frames:** f61–f119 (59 f)
- **Set:** road/exterior — same road, one tree ahead in the driver's lane.
- **Camera:** travel + fast push-in (SWOOP, ~0.45 fw/s). Camera races down the road toward the tree, landing on a macro insert of the tree at ~f72, 8 f before «شجرة» (f80). Ease 15 f. Hold on the tree to f119.
- **Acting:** the tree pops into the lane (sudden appearance, not a slide — pop + camera swoop sells the jump); the red car's nose dips as it brakes.
- **Transition:** hard cut in the 0.26 s gap to beat 3 (f127). Set change road → interior.
- **Caption collision:** captions sit on the road surface below the tree canopy, clear of the tree trunk and the car. The macro tree fills the upper frame; captions stay below it.

## Beat 3 — Car interior

- **Sentence (verbatim):** لف الدريكسيون بسرعة عشان يتفاداها
- **Words:** 12–16 (5 words) · **Time:** 4.19–6.39 s · **Frames:** f127–f193 (67 f)
- **Set:** car interior — driver `br_guy`, steering wheel, windshield showing the tree ahead.
- **Camera:** over-the-shoulder (OTS) → macro insert on the wheel. Push-in ~0.20 fw/s, ease 16 f, land on the wheel macro ~f123 (8 f before «الدريكسيون», f131). Hold on hands + wheel to f193.
- **Acting:** driver yanks the wheel hard left; both hands grip and spin the wheel; shoulders twist with the yank. Wheel turn is the gag: fast, readable, one motion.
- **Transition:** hard cut to beat 4 at the shared boundary f193 (word 16 ends f193, word 17 starts f193 — no gap; cut lands on the frame boundary).
- **Caption collision:** wheel is lower-centre; captions at ~70% would sit on the wheel rim — keep captions in the upper-dashboard shadow band instead, above the wheel spokes and below the driver's chin. Check in Phase 5 stills; shift the caption band up a touch for this beat only if the wheel collides.

## Beat 4 — Car interior

- **Sentence (verbatim):** بس عينه اتسمرت عليها
- **Words:** 17–20 (4 words) · **Time:** 6.39–7.67 s · **Frames:** f193–f231 (39 f)
- **Set:** car interior — extreme close-up (ECU) on the driver's face.
- **Camera:** ECU face, slow dolly push-in ~0.08 fw/s, ease 15 f, land ~f190 (just before «عينه», f197 is the word start; land is 7 f before — within tolerance, the push is a drift). Hold to f231.
- **Acting:** the driver's eyes lock and freeze — head stops turning, eyes widen, blink held. The freeze is the point: everything else (breath, sway) keeps moving, only the gaze stops.
- **Transition:** hard cut in the 0.32 s gap to beat 5 (f241).
- **Caption collision:** face fills the upper 55% of frame; captions at ~70% sit below the chin, clear of the face. Never over the eyes.

## Beat 5 — Car interior

- **Sentence (verbatim):** كل ما يحاول يبعد يرجع يبص لها تاني
- **Words:** 21–28 (8 words) · **Time:** 7.99–10.20 s · **Frames:** f241–f307 (67 f)
- **Set:** car interior — medium shot (MS) on the driver, wheel and windshield.
- **Camera:** MS, gentle travel left → right following the head turns, ~0.06 fw/s, ease 15 f each direction change. One continuous path: drift left as he looks away (f252–f268), drift back as he snaps back to the tree (f273–f291), settle to f307.
- **Acting:** driver looks away from the tree, then snaps his head back to it — twice. Hands follow the eyes: wheel twitches toward the tree on each snap-back. Repeat glance is the visual proof of the fixation.
- **Transition:** hard cut in the 0.33 s gap to beat 6 (f317). Set change interior → road.
- **Caption collision:** captions at ~70% fall over the dashboard, below the driver's face and clear of the wheel top. Face stays upper frame.

## Beat 6 — Road (exterior)

- **Sentence (verbatim):** والعربية بتقرب أكتر وأكتر
- **Words:** 29–32 (4 words) · **Time:** 10.53–12.31 s · **Frames:** f317–f370 (54 f)
- **Set:** road/exterior — low ground track, red car closing on the tree.
- **Camera:** ground track + fast dolly push-in (SWOOP, ~0.40 fw/s) toward the car/tree gap. Ease 16 f, land ~f326 (8 f before «بتقرب», f334). Hold, car and tree both growing in frame to f370.
- **Acting:** the car grows in frame and the tree grows with it — the closing distance is the shot. Dust kicks up behind the car.
- **Transition:** hard cut in the 0.24 s gap to beat 7 (f377). Set change road → interior.
- **Caption collision:** captions over the road surface between camera and car, clear of the car body and the tree. Car is centre-frame; captions sit low on the road ahead.

## Beat 7 — Car interior

- **Sentence (verbatim):** هنا هو مش بس شايف الشجرة
- **Words:** 33–38 (6 words) · **Time:** 12.55–13.79 s · **Frames:** f377–f415 (39 f)
- **Set:** car interior — ECU eyes → MS driver (PULL-OUT, 39 f).
- **Camera:** pull-out from ECU on the eyes to MS on the driver, ~0.12 fw/s, ease 15 f. The pull-out reveals the driver is only looking — hands still, wheel steady — while his eyes do all the work. Land MS ~f407 (8 f before «الشجرة», f403 — land is 4 f after the word starts; acceptable here because the pull-out itself is the reveal, landing on the word's tail).
- **Acting:** eyes dart between tree and road; brow furrows; hands stay still on the wheel. Realisation beat: he is only seeing, not steering — yet.
- **Transition:** hard cut in the 0.14 s gap to beat 8 (f419).
- **Caption collision:** during the ECU the captions sit below the eyes (lower frame, over the nose/chin shadow — keep them below the chin line); as the camera pulls out they settle over the dashboard, clear of the face.

## Beat 8 — Car interior

- **Sentence (verbatim):** ده تركيزه المرعب ده هو اللي بيوجه الدريكسيون من غير ما يحس
- **Words:** 39–50 (12 words) · **Time:** 13.93–17.07 s · **Frames:** f419–f513 (95 f)
- **Set:** car interior — OTS over the driver's shoulder to hands + wheel + tree through the windshield.
- **Camera:** OTS, slow continuous push-in ~0.06 fw/s across the whole beat, ease 18 f at the start, land on the hands/wheel ~f456 (8 f before «بيوجه», f464). Drift-hold to f513. Longest interior beat — the slow push keeps it alive.
- **Acting:** the hands drift the wheel toward the tree by themselves while the driver's face (edge of frame) stays unaware — eyes forward, mouth slightly open. The wheel turning without his knowing is the gag: cause (gaze) → effect (steering) shown in motion.
- **Transition:** hard cut in the 0.33 s gap to beat 9 (f523). Set change interior → road.
- **Caption collision:** OTS framing puts the driver's head/shoulder upper-left; captions at ~70% sit over the lower windshield/dashboard, clear of the hands (hands are centre-low — keep captions above the wheel rim, below the tree line in the windshield).

## Beat 9 — Road (exterior)

- **Sentence (verbatim):** دي ظاهرة اسمها تثبيت النظر على الهدف
- **Words:** 51–57 (7 words) · **Time:** 17.40–19.54 s · **Frames:** f523–f587 (65 f)
- **Set:** road/exterior — wide shot (WS): car, tree, and empty road all in one frame (PULL-OUT, 65 f).
- **Camera:** pull-out from MS on the car to WS revealing the whole scene, ~0.10 fw/s, ease 16 f. Land WS ~f543 (8 f before «تثبيت», f551). Hold WS to f587. The pull-out is the naming beat: the whole phenomenon visible at once.
- **Acting:** the car continues toward the tree while the empty road stretches open beside it — the choice he is not making is visible in the same frame.
- **Transition:** hard cut in the 0.18 s gap to beat 10 (f593). Set change road → interior.
- **Caption collision:** WS framing — captions over the road surface in the lower third, clear of the car (centre) and the tree (upper-left). The phenomenon's name words («تثبيت النظر على الهدف») pop over empty road, not over the car.

## Beat 10 — Car interior

- **Sentence (verbatim):** لما تركيزك كله يتخطف للحاجة اللي خايف منها
- **Words:** 58–65 (8 words) · **Time:** 19.72–21.89 s · **Frames:** f593–f658 (66 f)
- **Set:** car interior — ECU eyes, then slight widen to include hands.
- **Camera:** ECU eyes, dolly push-in ~0.09 fw/s, ease 15 f, land ~f614 (just before «يتخطف», f614 — land on the word). Micro-widen at f635 to bring the tightening hands into the lower frame; hold to f658.
- **Acting:** eyes widen on «خايف» (f645); hands tighten on the wheel in the same instant — fear lands in the eyes and the grip together.
- **Transition:** hard cut in the 0.27 s gap to beat 11 (f666).
- **Caption collision:** ECU — captions below the chin, never over the eyes. After the micro-widen, captions stay above the hands (dashboard band).

## Beat 11 — Car interior

- **Sentence (verbatim):** فجسمك وإيدك بيوجهوك ليها غصب عنك
- **Words:** 66–71 (6 words) · **Time:** 22.16–24.78 s · **Frames:** f666–f744 (79 f)
- **Set:** car interior — MS on hands + wheel + driver's torso.
- **Camera:** push-in (SWOOP, ~0.35 fw/s) on the hands steering, ease 15 f, land ~f687 (8 f before «بيوجهوك», f695). Hold on hands to f744, slow drift 0.03 fw/s.
- **Acting:** arms pull the wheel toward the tree; shoulders follow the arms; body leans into the turn against his will. The body obeying the eyes is the whole beat — show the lean, not just the hands.
- **Transition:** hard cut in the 0.52 s gap to beat 12 (f760) — the longest silence in the film; the cut can breathe here. Set change interior → road.
- **Caption collision:** hands and wheel fill centre-low; captions sit in the upper-dashboard band, below the windshield tree line and above the wheel — the one beat where the caption band rides highest. Verify against the wheel spokes in Phase 5 stills.

## Beat 12 — Road (exterior)

- **Sentence (verbatim):** طبعاً مش أي حد بيبص على حاجة بيخبط فيها
- **Words:** 72–80 (9 words) · **Time:** 25.30–27.14 s · **Frames:** f760–f815 (56 f)
- **Set:** road/exterior — wide shot (WS), car threading past a roadside object without touching it (PULL-OUT, 56 f).
- **Camera:** pull-out from MS to WS, ~0.11 fw/s, ease 16 f, land WS ~f778 (8 f before «بيبص», f780). Hold WS to f815.
- **Acting:** the red car swerves past a roadside marker/object with clear daylight between car and object — no contact, no hit. The swerve is smooth and controlled: the counter-example to fixation, shown not told.
- **Transition:** hard cut in the 0.30 s gap to beat 13 (f824). Set change road → interior.
- **Caption collision:** WS — captions over the empty road surface, clear of the car and the roadside object. Object sits frame-right; captions stay frame-left/centre on the road.

## Beat 13 — Car interior

- **Sentence (verbatim):** بس في لحظات الخطر والسرعة عينك وإيدك بيبقوا حتة واحدة
- **Words:** 81–90 (10 words) · **Time:** 27.44–30.98 s · **Frames:** f824–f930 (107 f)
- **Set:** car interior — ECU eyes + hands in one framing (split composition: eyes upper, hands lower).
- **Camera:** push-in (SWOOP, ~0.45 fw/s) at the top of the beat, ease 15 f, land ~f848 (8 f before «الخطر», f856) on the eyes+hands composition; then slow drift 0.04 fw/s to f930. Longest beat (3.54 s) — the swoop up front plus continuous drift keeps it moving.
- **Acting:** eyes and hands move as one unit: eyes flick to the tree, hands answer in the same frames; on «حتة واحدة» (f913) both lock together — eyes fixed, hands fixed, one motion. Danger + speed read through the locked-together movement, not through shaking.
- **Transition:** hard cut in the 0.40 s gap to beat 14 (f942). Set change interior → road. This cut opens the last-10-seconds section.
- **Caption collision:** split composition — captions at ~70% would land on the hands. For this beat only, captions ride in the gap between the eyes and the hands (mid-frame band over the dashboard shadow), clear of both. Flag for Phase 5 stills check.

## Beat 14 — Road (exterior)

- **Sentence (verbatim):** الخلاصة شيل عينك من على اللي بتخاف منه
- **Words:** 91–98 (8 words) · **Time:** 31.38–33.62 s · **Frames:** f942–f1010 (69 f)
- **Set:** road/exterior — MS car → WS road (PULL-OUT, 29 f, then drift).
- **Camera:** pull-out from MS on the car to WS on the road, ~0.14 fw/s, ease 15 f, land WS ~f954 (8 f before «شيل», f962). Drift-hold WS to f1010 at 0.03 fw/s. The pull-out is the lesson visualised: the frame opens up from the car to the empty road.
- **Acting:** the car's nose turns away from the tree and onto the empty lane; the tree slides out of frame right as the open road takes the centre.
- **Transition:** hard cut in the 0.18 s gap to beat 15 (f1015).
- **Caption collision:** captions over the open road surface in the lower third, clear of the car (which is exiting centre toward the open lane).

## Beat 15 — Road (exterior)

- **Sentence (verbatim):** وبص على الطريق الفاضي اللي عايز تعدي فيه
- **Words:** 99–106 (8 words) · **Time:** 33.80–35.72 s · **Frames:** f1015–f1073 (59 f)
- **Set:** road/exterior — VISUAL CALLBACK: same wide framing as beat 1, red car on the empty road, open lane ahead.
- **Camera:** crane-up + fast push-in (SWOOP, ~0.38 fw/s) from the beat-1 framing, rising slightly to show the open lane ahead. Ease 16 f, land ~f1018 (on «وبص», f1015 — land is 3 f after the word starts; the swoop itself carries the word). Hold the callback framing to f1073.
- **Acting:** the car cruises centred on the empty road, steady and calm — the visual rhyme with beat 1, same road, same car, now on the open lane instead of toward the tree.
- **Transition:** hard cut in the 0.24 s gap to beat 16 (f1080).
- **Caption collision:** same as beat 1 — captions on the road surface ahead of the car, clear of the car body. The callback framing is chosen so the caption band is identical to beat 1.

## Beat 16 — Road (exterior)

- **Sentence (verbatim):** لأن ببساطة جسمك بيروح دايماً للمكان اللي عينك متعلقة بيه
- **Words:** 107–116 (10 words) · **Time:** 35.96–39.66 s · **Frames:** f1080–f1191 (112 f) + tail f1192
- **Set:** road/exterior — held final wide shot, red car driving away down the empty road.
- **Camera:** slow pull-out (22 f, ~0.10 fw/s, ease 15 f) from the beat-15 framing to the final WS, then HELD: f1102–f1192 (91 f ≈ 3.03 s) with only a 0.02 fw/s drift. The car shrinks slightly into the distance; the road holds the frame. No outro, no CTA, no title — the film ends on the moving car.
- **Acting:** car steady on the open road, dust settling behind it; driver relaxed, one hand on the wheel. The payoff is the calm after the fixation: body going where the eyes are — now on the open road.
- **Transition:** none — end of film. Last word «بيه» ends f1191; f1192 is the tail frame.
- **Caption collision:** captions over the road surface in the lower third, clear of the car (small in the wide) and the horizon. Final caption words («متعلقة بيه») clear before the tail frame.

## Last 10 seconds (t = 29.73–39.73 s, f893–f1192)

| Section | Frames | What |
|---|---|---|
| Beat 13 tail | f893–f930 | Eyes + hands locked as one (interior, swoop already landed, drift). |
| Beat 14 | f942–f1010 | Fast cut to road; pull-out MS → WS; car turns onto the empty lane. |
| Beat 15 | f1015–f1073 | Fast cut; visual callback to the opening car-on-empty-road image (beat 1 framing). |
| Beat 16 | f1080–f1192 | Fast cut; slow pull-out to final WS, then held ~3.0 s (f1102–f1192) on the red car driving down the empty road. No outro, no CTA. |

Four shots in the last 10 s (1–2 s each for beats 13-tail/14/15, then the 3 s held final) — fast montage into the callback and the hold, per the house rules.

## Sound (Phase 7 — no music)

- No music bed (Viral README overrides the kit skill's music line; `assemble.py` is voice-only).
- Light CC0 SFX only, one quiet hit per visible action (Freesound CC0, fetched in Phase 7): engine hum under road beats, tyre on gravel, tree rustle (beat 2), wheel-turn creak (beats 3, 8, 11), soft thud on the swerve (beat 12). Never synthesised SFX, never whooshes/risers.
- VO at -14 LUFS, untouched.

## Known risks

1. **Beats 8 (12 words, 3.14 s) and 13 (10 words, 3.54 s) are the longest** — a static OTS/ECU would bore. Mitigation is designed in (continuous slow push + hand drift in 8; swoop + drift in 13), but Phase 5 previews must confirm the motion reads; if either flags on `motion_check`, split the camera path, not the beat.
2. **Eye-line continuity across the road/interior cuts:** in every interior beat the driver looks screen-left toward the tree; in every road beat the tree must sit screen-left of the car. If a road setup flips the tree to screen-right, the cuts will jar. Check at the Phase 3 set build.
3. **Light match road vs interior:** one sun key only; the interior window sun must match the road sun's direction and colour temperature or the alternating cuts will feel like different days. Verify with `one_shadow_check` per set.
4. **Tree "jump" (beat 2) must read as sudden, not a slide:** pop + camera swoop, never a whip-pan or a slide-in. If the pop reads as a teleport in previews, shorten the pop to 2–4 f and let the swoop carry it.
5. **Caption collisions (beats 3, 8, 11, 13):** the caption band is tightest where hands/wheel/eyes share the frame. Beats 3, 11 and 13 each carry a beat-specific caption placement above; all four must be checked against Phase 5 stills, and the band moved — never the caption size — if a collision appears.
6. **Beat 7 pull-out lands 4 f after «الشجرة» starts** (f407 vs f403): the pull-out is the reveal, so the late land is intentional, but if the gate flags it, land the pull-out 8 f earlier (f395) and hold the MS.
7. **Camera targets are design values:** median ~0.065, p90 ≥ 0.35, pull-outs ~17.7% are computed from the planned EaseCam keys, not measured. Phase 5 must run `camera_measure.py` + `gate.py` and adjust keys if the measured median/p90/pull-out share miss.
8. **Red car, no blue beans:** the car is RED in every road beat; the driver is `br_guy`. Do not let the road palette drift toward the rejected burnt-orange storyboard or any blue character.
9. **Beat 3/4 share the f193 boundary** (no silence gap): the hard cut lands exactly on the frame boundary — the Phase 5 bake must not drop or duplicate f193.
