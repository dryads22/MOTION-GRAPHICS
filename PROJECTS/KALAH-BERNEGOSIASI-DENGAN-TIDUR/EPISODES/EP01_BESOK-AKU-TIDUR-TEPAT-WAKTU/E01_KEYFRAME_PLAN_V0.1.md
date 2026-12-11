# EPISODE 01 — KEYFRAME PLAN V0.1

**Episode:** BESOK AKU TIDUR TEPAT WAKTU  
**Status:** APPROVED / LOCKED by user on 2026-12-11  
**Narrative source:** E01_SCRIPT_VO_V0.2.md (locked)  
**Storyboard source:** E01_STORYBOARD_PLAN_V0.2.md (approved as basis)  
**Visual source:** VISUAL BIBLE V1.0 (approved / locked)  
**Format:** 9:16 vertical  
**Style:** cinematic realistic 3D  
**Target runtime:** 60 seconds  
**Generation constraint:** Google Flow clips maximum 8 seconds

## Continuity lock

Use the approved SLEEPER_01 character reference, ENV_BEDROOM_01 environment master, and five approved prop references as fixed visual sources. Character identity, clothing, bedroom layout, prop design, and lighting logic must remain consistent. Do not add accessories or furniture. Do not rely on generated text for clocks, phone UI, subtitles, or CTA.

## Keyframe coverage

The 11 storyboard clips are grouped into 8 visual keyframes to reduce redundant image generation while preserving meaningful changes in pose, framing, and story state. Reuse a keyframe as a visual reference for adjacent clips only when the pose and camera composition genuinely match.

| KF | Storyboard clips | Narrative purpose | Proposed composition |
|---|---|---|---|
| KF01 | C01 | Opening mystery: sleepy but reaching for phone | Medium-wide vertical view; SLEEPER_01 beside the bed, visibly tired, hand reaching toward PROP_PHONE_01; room establishes ENV_BEDROOM_01. |
| KF02 | C02 | Context: bedtime intention versus behavior | Medium shot; character seated at bed edge with phone, prepared bedroom visible; restrained, slightly conflicted expression. |
| KF03 | C03 | 21.00 to 22.00 passage | Medium close-up / insert-friendly composition; character still engaged with phone; leave clean negative space for editor-added time graphic. |
| KF04 | C04 | 23.00 to 03.00 time drift | Similar spatial axis to KF03, but later-night mood; character remains absorbed, posture slightly more slouched; preserve room and object continuity. |
| KF05 | C05–C06 | Aha: recognition of bedtime procrastination | Frontal medium close-up; phone lowered slightly; thoughtful recognition, not exaggerated surprise; clean negative space for term overlay. |
| KF06 | C07 | Payoff: intention and action do not align | Medium close-up; phone lowered or resting on bed; character reflects calmly, non-judgmental expression. |
| KF07 | C08–C09 | Payoff resolution then next-episode hook | KF07A: settled reflective look to close current message. KF07B: subtle glance toward phone to tease next episode. Treat as two distinct pose variants if one image cannot support both cleanly. |
| KF08 | C10–C11 | CTA and return invitation | Simple clean closing composition with character in bedroom, calm direct gaze and sufficient safe negative space for editor-added CTA and end-card text. |

## Shot and asset notes

- The exact time labels 21.00, 22.00, 23.00, and 03.00 must be composited in editing.
- Phone screen content must be created in post or replaced with a controlled screen asset; avoid illegible AI-generated UI.
- Do not show the character already asleep at the opening. The story is about delaying the act of going to bed.
- Maintain screen direction and room geography across KF01–KF08.
- Do not introduce a second person, pets, extra devices, or unrelated decor.
- Keep the emotional arc subtle: tired → distracted → absorbed → recognition → reflection.
- CTA and teaser overlays must not cover the character's face.

## Approval checklist

- [x] User approves the 8-keyframe coverage approach.
- [x] User approves the proposed framing and emotional progression.
- [x] User approves the KF07A / KF07B pose variants.
- [x] Individual keyframe prompts prepared in E01_KEYFRAME_PROMPTS_V0.1.md.
- [ ] Generated keyframe images are reviewed by user before being locked.
- [ ] Final Google Flow prompts are prepared using approved keyframes.
- [ ] Recorded VO timing is checked against the 60-second edit.

**Approval note:** The keyframe plan is locked as the approved production plan. This does not automatically approve generated keyframe images; each generated image must still be reviewed and explicitly locked by the user.