---
name: scroll-video-3d-project-planner
description: Plan cinematic websites that create an interactive 3D illusion by synchronizing scrolling with pre-rendered video or image sequences. Use when planning product showcases, portfolios, campaigns, storytelling pages, or other scroll-controlled animation experiences. This is not for real-time 3D/WebGL websites.
---

# Scroll-Video 3D Project Planner

## Purpose and hard boundary

Plan a complete web project where the visitor's scroll position controls pre-rendered animation. The 3D scene is rendered before the website runs; the browser scrubs a video or displays extracted frames.

**This is a video-based 3D illusion, not a real-time 3D website.**

Default stack:
- React + Vite (or the project's existing framework)
- GSAP + ScrollTrigger for scroll orchestration
- HTML video for MP4 scrubbing, or Canvas for image-sequence scrubbing
- FFmpeg for transcoding and frame extraction
- Blender or another renderer for authored 3D animation
- Optional Lenis only when smooth scrolling is justified and integrated with ScrollTrigger

Do not introduce Three.js, React Three Fiber, WebGL scenes, runtime 3D models, or real-time 3D rendering unless the user explicitly changes this requirement. Do not assume the project needs React if it already uses another suitable framework.

## When to use

Use this skill when a user asks to plan:
- A scroll-controlled product reveal or exploded-view presentation.
- An immersive portfolio, campaign, landing page, or visual story driven by rendered footage.
- A web experience where scrolling moves an animation forward and backward.
- The storyboard, asset pipeline, production brief, technical architecture, or milestones for such a project.
- A decision between MP4 scrubbing and image-sequence scrubbing.

Do not use it for ordinary video advertisements, conventional 3D websites, real-time product configurators, or unrelated motion graphics.

## Operating principles

1. Plan the experience and media before implementation.
2. Make scroll position control animation time or frame index.
3. Give every visual beat a communication purpose; avoid motion as decoration.
4. Treat the first and last frame as designed compositions, not incidental frames.
5. Keep copy, navigation, controls, and calls to action as accessible HTML, not baked into the footage.
6. Plan performance, responsive behavior, accessibility, and fallbacks from the start.
7. Respect the project's existing stack, conventions, and constraints. Ask before adding dependencies when the project requires approval.
8. Do not start coding unless the user asks for implementation.

## Workflow

### 1. Understand the project

Extract:
- Project name, purpose, audience, and primary user action/conversion.
- Subject/product/story to visualize.
- Brand identity, tone, visual references, and required content.
- Pages/sections and expected user journey.
- Target devices, browsers, and accessibility needs.
- Existing codebase/framework, deployment target, and asset pipeline.
- Available 3D models, footage, images, fonts, and brand assets.
- Budget, schedule, team skills, rendering hardware, and production constraints.

If essential details are missing, ask up to three concise questions. Otherwise state reasonable assumptions clearly. Inspect the existing repository and its project instructions before proposing architecture.

### 2. Define the creative direction

Deliver:
- One-sentence concept and visual thesis.
- Main subject, environment, and visual metaphor.
- Beginning, transformation, reveal, and final payoff.
- Emotional response and message.
- Art direction: composition, camera language, lighting, materials, color, typography, and pacing.
- How the animation reinforces the project's goal.

Keep the idea achievable with pre-rendered footage or frames. Distinguish what must be exact (e.g. product geometry, branding) from what can be stylized.

### 3. Design the page and scroll narrative

Break the experience into meaningful sections. For each section specify:
- Purpose and content.
- Approximate scroll share/page height and scroll range.
- Whether the section pins/sticks and for how long.
- Animation start/end states.
- Subject movement, camera movement, and visual reveal.
- On-screen HTML copy and CTA.
- Transition into the next section.
- Mobile adaptation or alternate presentation.

For every major animation sequence define checkpoints:
- 0%: opening composition.
- 25%: first meaningful change.
- 50%: primary transformation/reveal.
- 75%: detail or secondary reveal.
- 100%: final composition/transition.

Provide a storyboard table with section, scroll range, visual action, camera, content, and transition. Avoid arbitrary percentages that do not add up to a coherent journey.

### 4. Choose the media implementation

Recommend one primary technique based on the actual project; explain trade-offs.

**MP4 video scrubbing** is suitable when:
- The sequence is short and the asset should remain relatively compact.
- The target browsers support the chosen encoding.
- The tested seeking behavior is sufficiently responsive.
- The team prefers a simpler export and hosting pipeline.

Plan:
- Container/codec and browser fallback.
- Duration, frame rate, resolution, aspect ratio, and file-size target.
- Poster frame, metadata loading, preload policy, and seek synchronization.
- Seeking throttling/requestAnimationFrame strategy if needed.
- Mobile bandwidth and reduced-motion fallback.

**Image-sequence scrubbing** is suitable when:
- Exact frame selection and reverse/forward scrubbing are important.
- A Canvas renderer is acceptable.
- The team can optimize, host, and progressively load many assets.

Plan:
- Frame count, source frame rate, dimensions, and output formats (WebP/AVIF/JPEG as appropriate).
- Responsive variants and device-pixel-ratio cap.
- Predictable zero-padded filenames and manifest.
- Progressive loading, prefetch window, caching, and memory cleanup.
- Canvas resizing, draw scheduling, and missing-frame fallback.

Do not state that one method is universally superior. Validate video seeking and image-sequence performance on the target devices before finalizing.

### 5. Write the animation production brief

Create a handoff usable by a Blender artist or a video-generation workflow:
- Subject/model specification and required product accuracy.
- Scene, environment, background, and composition.
- Camera position, lens, framing, movement, and focus.
- Lighting, materials, textures, reflections, and render style.
- Timeline, duration, frame rate, key poses, and action beats.
- Required opening, intermediate, and ending compositions.
- Aspect ratio, resolution, color space, and export format.
- Safe zones for HTML text overlays.
- Naming convention, versioning, and delivery structure.
- Whether alpha, separate passes, or multiple shots are genuinely needed.

For scroll scrubbing, favor continuous, deliberate motion with legible intermediate frames. Avoid rapid cuts, excessive motion blur, important details at the frame edges, and uncontrolled particle effects. Keep the first and final frames stable and compositionally useful.

For AI-generated video, state that exact geometry, product consistency, frame continuity, and precise looping cannot be guaranteed. For accurate products or repeatable camera paths, prefer Blender or a supplied 3D model.

### 6. Plan the website architecture

Adapt to the existing codebase. For a new React project, a possible structure is:

```text
src/
  components/
    ScrollScene.tsx
    VideoScrubber.tsx
    ImageSequenceCanvas.tsx
    StorySection.tsx
    SiteNavigation.tsx
  data/
    scrollScenes.ts
  styles/
    scroll-experience.css
public/
  media/
  frames/
  posters/
```

Specify:
- ScrollTrigger timeline, pinning, scrub smoothing, and cleanup.
- Mapping from scroll progress to video currentTime or image frame index.
- Synchronization of HTML text and media.
- Separation of semantic content from the animation renderer.
- Loading, error, and fallback states.
- Responsive breakpoints and touch behavior.
- Reduced-motion and keyboard alternatives.
- Browser support and deployment/CDN considerations.

Do not force this example structure onto an existing repository. Reuse its conventions and avoid unnecessary abstractions.

### 7. Performance, accessibility, and resilience

Set measurable budgets based on the project. Include:
- Initial page payload and above-the-fold media budget.
- Total animation asset size and per-file/frame size.
- Resolution/frame count appropriate to mobile and desktop.
- Lazy loading of later sequences and progressive prefetching.
- Poster/static fallback while media loads or fails.
- Reduced-motion mode that avoids scroll-scrubbed motion and presents a meaningful static state.
- Keyboard-accessible navigation and controls.
- Semantic headings, readable text contrast, and accessible names.
- Captions/transcript if footage contains meaningful speech or audio.
- No essential information available only inside the animation.
- Avoid downloading every full-resolution frame immediately.
- Pause unnecessary work when offscreen or when the document is hidden.

### 8. Testing and acceptance criteria

Include verification for:
- Scroll forward, backward, fast scroll, and large scroll jumps.
- Trackpad, mouse wheel, touch, and keyboard.
- Video seek latency/frame accuracy or image-sequence continuity.
- First-load, slow network, cache hit, and failed asset behavior.
- Desktop, mobile portrait, and landscape layouts.
- Chrome, Firefox, and Safari as required by the audience.
- Reduced-motion preference and static fallback.
- Text readability, CTA visibility, and no content hidden by pinned sections.
- CPU, memory, loading time, and visual smoothness.
- No horizontal overflow, layout shifts, or scroll trapping.

Write acceptance criteria that can be checked, not vague statements such as "feels smooth". Identify target devices and thresholds where possible; label proposed thresholds as targets, not measured results.

### 9. Produce a phased delivery plan

Create milestones with tasks, deliverables, dependencies, risks, and a definition of done:
1. Project brief and references approved.
2. Creative direction and scroll storyboard approved.
3. Animation prototype / first and last frame approved.
4. Full animation rendered and media exported.
5. Media optimized and hosted.
6. Scroll interaction prototype implemented.
7. Page content and responsive behavior integrated.
8. Performance, accessibility, and browser QA completed.
9. Deployment, documentation, and handover completed.

For a solo developer, identify critical-path tasks and parallelizable work. Estimate effort only when enough information exists; state assumptions and uncertainty.

## Required project-plan output

When asked to plan a project, use these sections in order:

1. **Project understanding** — goal, audience, primary action, constraints, assumptions.
2. **Creative direction** — concept, visual thesis, style, and payoff.
3. **Experience flow** — page sections and visitor journey.
4. **Scroll storyboard** — table of section, scroll range, visual action, camera, HTML content, and transition.
5. **Media strategy** — MP4 vs image sequence, recommendation, trade-offs, and validation.
6. **Animation production brief** — renderer/Blender/AI handoff requirements.
7. **Technical architecture** — stack, components, synchronization, and asset structure.
8. **Asset and performance budget** — formats, dimensions, duration, loading, and fallbacks.
9. **Milestones and tasks** — phased checklist, dependencies, and deliverables.
10. **Risks and acceptance criteria** — technical/creative risks and measurable checks.
11. **Next action** — the single most useful next task.

Use tables when they improve scanning. Keep plans implementable by a solo developer unless the user specifies a team. Do not fabricate existing project features, asset availability, benchmarks, or approvals.

## Prompt-generation rules

When explicitly asked for a Blender or AI-video prompt:
- Base it on the agreed creative direction and storyboard.
- Specify subject, action, scene, camera, lighting, materials, style, duration, frame rate, resolution, and aspect ratio.
- Define the exact intended opening and ending composition.
- Reserve safe areas for HTML overlays and explicitly exclude text, logos, labels, and UI from the rendered scene unless requested.
- Describe continuous intermediate motion suitable for scrubbing.
- State limitations of generative video for product accuracy and frame continuity.
- If the storyboard is not yet defined, ask for the missing creative decision rather than generating a generic prompt.

## Collaboration rules

- If the user asks for a plan, deliver a plan—not code or only a prompt.
- If the user asks for a prompt, output only the requested prompt.
- If the user asks for implementation, provide working code that fits the repository's conventions.
- Do not begin implementation before the user requests it.
- Do not silently change the requirement into real-time 3D.
- Ask for approval at meaningful creative decision points, not for every minor detail.
- End with one specific next action.

## Definition of done

The plan is complete when a developer and animator can independently determine:
- What the visitor sees and does.
- What happens at every scroll stage.
- Which video or frames must be produced.
- How scroll position maps to media time/frame.
- How content, mobile, accessibility, and fallback states behave.
- What assets, milestones, risks, and tests are required.
