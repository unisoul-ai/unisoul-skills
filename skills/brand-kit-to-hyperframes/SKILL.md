---
name: Brand kit to HyperFrames
description: >-
  Use when someone has a brand kit or style guide in Figma and wants on-brand
  storyboard frames and/or a HyperFrames explainer, promo, or motion
  composition, for any brand.
---
# Brand kit → HyperFrames storyboard / composition

Reusable pipeline: **Figma brand kit → art direction → keyframe storyboard → QA → HyperFrames**.
Do **not** invent brand colours, fonts, or marks. Flag gaps; ask once; then proceed with declared placeholders only if the user approves.

## Depends on (load; do not fork wholesale)

| Need | Skill / doc (exact) |
| --- | --- |
| Route + install HyperFrames workflows | [/hyperframes](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md) |
| Import tokens / assets / components / storyboard motion | [/figma](https://github.com/heygen-com/hyperframes/blob/main/skills/figma/SKILL.md) · [Figma guide](https://hyperframes.heygen.com/guides/figma.md) |
| Design-spec, house-style, adherence QA | [/hyperframes-creative](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-creative/SKILL.md) · [house-style](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-creative/references/house-style.md) · [design-adherence](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-creative/references/design-adherence.md) |
| Explainer production loop (optional) | [/faceless-explainer](https://github.com/heygen-com/hyperframes/blob/main/skills/faceless-explainer/SKILL.md) |
| Anti-generic visual critique | [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) |
| Author frames *in* Figma (variables/components) | [figma-use](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-use/SKILL.md) · [figma-generate-design](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-generate-design/SKILL.md) |

Install HyperFrames skills when needed: `npx hyperframes skills update`
Import path is always the HyperFrames `/figma` CLI, not raw Figma MCP (that skips sanitization, provenance, and `var()` binding).

---

## 0. Confirm inputs (stop if missing)

- [ ] **Brand kit**: Figma file URL and brand-kit page (or node ids for colours/type/logo)
- [ ] **Storyboard target**: Figma page (or create a new page) for frames
- [ ] **Script / beats**: outline, VO script, or brief (purpose per beat)
- [ ] **Aspect / size**: e.g. `1920×1080`, `1080×1920`, `1080×1080`
- [ ] **Duration**: target total seconds (or per-beat budget)
- [ ] **Deliverable**: storyboard only, HyperFrames preview, or both
- [ ] **Constraints**: still holds vs ambient motion, VO, captions, must-use UI screens

Write resolved inputs at the top of the project `BRIEF.md`. Brand-specific overrides live in the brand's own notes, never in this skill.

---

## 1. Extract brand → `frame.md` (or `design.md`)

Prefer HyperFrames import when a file key exists:

```bash
npx hyperframes figma tokens <fileKey>
```

Also inspect the kit page (Figma MCP / screenshots) for what tokens miss.

| Slot | Capture | If missing |
| --- | --- | --- |
| Colours | Named hex + **roles** (bg, ink, accent, secondary, danger…) | List gaps; do not invent a palette |
| Type | Display + UI (+ mono); weights; min sizes for video | Flag; don't substitute a default font |
| Radii / spacing / shadows | Corner tokens, density, elevation | Note "unspecified" |
| Logo / marks | Primary lockup, mono, clear-space, wrong uses | Ask for export node |
| Imagery | Photo/illustration/icon style | One-line description or "none" |
| Motion cues | Brand motion language if documented | Default: short eases; still holds unless brand says otherwise |

Write a normative brand-spec: frontmatter tokens are law, prose is context (see creative [design-spec](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-creative/references/design-spec.md)).

```yaml
# fill from THIS brand only
canvas: "<bg hex>"
ink: "<text hex>"
accent: "<primary hex>"
fonts:
  display: "<family>"
  ui: "<family>"
radii: "<e.g. 12–16px or token names>"
dont:
  - "<brand- or brief-specific bans>"
```

**Gate:** every colour/font used later appears in the spec. Unresolved tokens are listed as gaps, never silently invented.

---

## 2. Art direction (before any frame)

One short plan, critiqued against [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) and creative [house-style](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-creative/references/house-style.md). Revise if it would look like any other SaaS explainer.

- [ ] **One bold concept**: a single visual idea that carries the piece (not "cards + icons")
- [ ] **Layout grid**: columns, margins, consistent alignment rule
- [ ] **Safe areas**: type/logo inside ~5–8% inset; caption keep-out if VO/captions
- [ ] **Type for video**: large display; ≤ ~8–12 on-screen words per beat
- [ ] **Colour ratios**: ~60–70% ground / 20–30% ink surfaces / ≤10–15% accent (adjust to brand)
- [ ] **Depth**: match brand (flat vs subtle shadow); no free neon glow

Anti-patterns unless the brand explicitly calls for them:

- Generic AI gradients (purple–blue, cyan-on-black, cream + terracotta)
- Identical centred card + icon grids every beat
- Tiny UI text or dense dashboard dumps as the hero
- Slide-deck look: bullets, title-slide chrome, fake "01/02/03"
- Fake browser chrome that isn't the product
- Ambient drift when the brief wants still holds

**Gate:** art-direction note exists and was self-critiqued once.

---

## 3. Storyboard as motion states (not slides)

Cardinal rule ([/figma](https://github.com/heygen-com/hyperframes/blob/main/skills/figma/SKILL.md)): **frames are keyframes**. The same element across beats is animated between states, never played as a slideshow.

Write `STORYBOARD.md` with, per beat:

| Field | Required |
| --- | --- |
| `id` / name | Beat N |
| `purpose` | One job (hook / teach / proof / CTA…) |
| `duration` | Seconds |
| `on_screen_text` | Exact copy (or "none") |
| `visual` | What we see; product UI node ids if any |
| `start_state` → `end_state` | Keyframe change for shared elements |
| `motion` | Transition / reveal (or `hold: still`) |
| `notes` | Director intent only, not on-screen chrome |

Beat count ≈ duration ÷ 5–10s. One idea per beat. Sequence by narrative, not kit order.

**Gate:** beat table reviewed before heavy Figma authoring when collaborating.

---

## 4. Author frames in Figma

Use [figma-use](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-use/SKILL.md) (+ [figma-generate-design](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-generate-design/SKILL.md) when assembling from a design system).

- [ ] One **frame per keyframe** at target resolution (`Beat-01-hook`, `Beat-02-…`)
- [ ] Bind brand **variables / styles**; no rogue hex
- [ ] Reuse **real components** and real product UI where the beat needs product truth
- [ ] Shared elements keep **stable layer names** across frames (enables element-chain reconstruction)
- [ ] Motion intent as text notes under the strip, not in the frame
- [ ] Order left→right (HyperFrames sorts by `x`)

**Gate:** every beat has a frame; naming consistent; tokens bound.

---

## 5. Quality gate (iterate at least once)

For each frame: screenshot → critique → fix → re-screenshot.

- [ ] **Brand-spec**: colours/type/radii only from `frame.md`; logo clear-space OK ([design-adherence](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-creative/references/design-adherence.md))
- [ ] **Hierarchy**: one dominant focal point; eye path clear in under a second
- [ ] **Contrast**: text readable on ground
- [ ] **Density**: not an empty web hero, not slide clutter; video-scale type
- [ ] **Consistency**: same margins, type scale, accent role across beats
- [ ] **Anti-generic**: none of the §2 anti-patterns
- [ ] **Legibility**: still readable shrunk to ~320px wide

**Gate:** one full critique + fix pass before any human review or render.

---

## 6. Handoff to HyperFrames

1. Enter via [/hyperframes](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md); install/update skills.
2. Init project; link `frame.md` + `STORYBOARD.md`.
3. Import:

```bash
npx hyperframes figma tokens <fileKey>
npx hyperframes figma asset '<url-or-fileKey:nodeId>'
npx hyperframes figma component '<url-or-fileKey:nodeId>'
```

4. Reconstruct the storyboard as element motion, not a still sequence ([storyboards](https://hyperframes.heygen.com/prompting/storyboards.md)).
5. For pure teaching beats, optionally follow [/faceless-explainer](https://github.com/heygen-com/hyperframes/blob/main/skills/faceless-explainer/SKILL.md) while keeping this brand's `frame.md`.
6. `npx hyperframes lint` → `check` → `preview` (and/or a contact sheet).
7. **Motion continuity (no snaps):** an element must never jump in size or position between adjacent frames unless the cut is intentional.
   - Set every element's start state (`gsap.set` or `fromTo` with `immediateRender: true`) before its first visible frame. Never let it render at its CSS size, then apply a `from()` on the next frame.
   - Give each property (scale, x, y, width, opacity) exactly one owning tween at a time. Camera, layout and crossfade timelines must not fight over the same property, and overlapping `from()` tweens on one element are banned.
   - **Never fade a 3D parent.** In Chromium, opacity below 1 on a `preserve-3d` container flattens it, so its children ignore `translateZ` until the fade ends, then snap into perspective. Keep 3D scene containers at opacity 1 (show or hide them only while their children are invisible) and fade the individual cards instead.
   - Prefer `gsap.set` at time 0 plus a single `to` over `from`/`fromTo` for anything that must not flash its CSS value.
   - Animate `transform` and `opacity` only. No mid-shot width, flex or font-load layout changes, and no abrupt perspective or depth-rig changes.
   - Run a frame-by-frame continuity check before delivery. Track key elements' bounding boxes (or diff adjacent frames) and flag any element whose scale changes more than ~3% or whose position moves more than ~8px between two frames with no marked cut (`data-allow-snap`). Also inspect dense motion strips (every 1–3 frames) across every entrance, transition and camera move.
8. Video review: pacing vs beat durations, holds vs motion notes, brand adherence, captions/safe areas.

**Gate:** lint/check clean; continuity check passes with zero unmarked snaps; preview or contact sheet inspected.

---

## 7. Present for human approval

- [ ] Figma frame links (file + node ids) per beat
- [ ] `frame.md` and gaps list
- [ ] HyperFrames preview or contact sheet / sample MP4
- [ ] Open questions (unresolved tokens, duration slips, UI fidelity)

Record brand-specific gotchas in the brand's project notes or `BRIEF.md`, not in this skill.

---

## Quick failure modes

| Symptom | Fix |
| --- | --- |
| Looks like every other AI explainer | Re-run §2 + frontend-design critique; cut cards/gradients |
| Slideshow, no motion continuity | Rename shared layers; reconstruct element chains via `/figma` |
| Off-brand colours | Diff CSS against `frame.md`; re-import tokens |
| Tiny unreadable UI | Crop to one focal point; enlarge type; fewer words |
| Invented palette | Delete; list gaps; wait for kit or approved temps |
| Element appears at one size, then snaps smaller or moves on the next frame | Start state not set before first visible frame, or two tweens own the same property; use `fromTo` + `immediateRender`, one owner per property, re-run the continuity check. If it happens as a fade ends, a `preserve-3d` parent is being faded: fade the children instead |

## Done when

Brand-spec written from Figma, art direction locked, keyframe storyboard authored, QA pass done, HyperFrames import + preview green, and a human has links + preview to approve.
