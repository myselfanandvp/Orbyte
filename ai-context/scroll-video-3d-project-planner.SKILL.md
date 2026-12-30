---
description: Plan cinematic, scroll-controlled 3D illusion websites
  built from rendered video or image sequences rather than real-time 3D.
  Use when planning a project, product page, portfolio, launch page, or
  interactive story that synchronizes scrolling with pre-rendered
  animation.
name: scroll-video-3d-project-planner
---

# Scroll-Video 3D Project Planner

## Purpose

Turn a project brief into a production-ready plan for a video-based
interactive 3D website.

The website must create the illusion of interactive 3D by controlling
pre-rendered footage or rendered frames with scroll position. It is
**not** a real-time 3D website.

Default implementation stack: - React + Vite - GSAP + ScrollTrigger for
scroll progress - HTML video for MP4 scrubbing, or Canvas for
image-sequence scrubbing - FFmpeg for transcoding and frame extraction -
Blender or another renderer for creating the 3D animation - Optional
Lenis for smooth scrolling

Do not introduce Three.js, React Three Fiber, WebGL scenes, or real-time
3D rendering unless the user explicitly changes the requirement.

## When to use

Use this skill when the user wants to: - Plan a website where a
3D-looking product or scene reacts to scrolling. - Plan the animation,
storyboards, assets, sections, and implementation before coding. - Turn
a project brief into a sequence of scroll-controlled visual moments. -
Decide between MP4 video scrubbing and image-sequence scrubbing. -
Prepare Blender animation direction or AI-video prompts for a web
experience.

Do not use this skill for ordinary video ads, conventional 3D websites,
real-time configurators, or unrelated motion graphics.

## Core principles

1.  **Plan the experience before the code.** Identify the website goal,
    audience, main subject, and intended user action.
2.  **One continuous visual narrative.** Each scroll section should move
    the subject or camera toward a clear visual payoff.
3.  **Scroll controls time.** Define what the animation shows at 0%,
    25%, 50%, 75%, and 100% of each sequence.
4.  **Pre-rendered only.** The 3D scene is created before runtime. The
    browser only displays video frames or extracted images.
5.  **Web performance is a design constraint.** Plan duration,
    resolution, frame rate, compression, loading, mobile behavior, and
    fallback states from the beginning.
6.  **Readable content remains important.** Text, navigation, calls to
    action, and accessibility must work independently of the animation.
7.  **Be honest about feasibility.** Do not promise perfect frame
    accuracy from every browser/video codec. Test the target browsers
    and devices.

## Workflow

### Step 1: Understand the project

Extract or establish: - Project name and purpose - Product, subject, or
story being shown - Target audience - Primary conversion or action -
Brand mood and visual direction - Target devices and browsers - Required
pages or sections - Available assets, references, and source footage -
Production constraints: budget, time, hardware, and tools

If essential information is missing, ask no more than three concise
questions. Otherwise make sensible assumptions and label them.

### Step 2: Define the creative concept

Write: - One-sentence concept - Main visual metaphor - Subject and
environment - Beginning, transformation, and payoff - Desired emotional
response - Visual style, lighting, color palette, camera language - How
the visual supports the project's message

Keep the concept achievable with pre-rendered footage or frames.

### Step 3: Design the scroll narrative

Break the page into sections. For every section specify: - Section name
and purpose - Approximate scroll share or page height - Text/content
displayed - Animation start and end state - Camera movement - Subject
movement or transformation - Scroll range (for example, 0--20%) -
Whether the section is pinned - Transition into the next section - CTA
or interaction, if any

Create a scroll beat map with at least these checkpoints for each major
sequence: - 0%: opening composition - 25%: first visible change - 50%:
main transformation or reveal - 75%: detail or secondary reveal - 100%:
final composition / transition

Avoid adding motion merely for decoration. Every beat should communicate
something.

### Step 4: Choose the media technique

Recommend one primary approach and explain why.

**MP4 video scrubbing** Choose when: - The animation is relatively short
and compact. - The user wants a simple asset pipeline. - The target
browser/device set supports the chosen codec well. - Approximate seeking
is acceptable after testing.

Plan: - Video codec/container and fallback - Resolution and frame rate -
Duration and file-size budget - Preload strategy - Metadata loading and
seek handling - Poster image and reduced-motion fallback

**Image-sequence scrubbing** Choose when: - Precise frame selection
matters. - The animation needs reliable reverse/forward frame control. -
A Canvas renderer is acceptable. - The team can manage many optimized
image assets.

Plan: - Frame count and frame rate - WebP/AVIF/JPEG format choice and
browser support - Responsive resolutions - Asset naming convention -
Loading and caching strategy - Canvas sizing and device-pixel-ratio
limits - Progressive frame loading and fallback

Do not claim one method is universally better. Base the decision on the
actual brief and performance budget.

### Step 5: Create the animation production brief

Prepare a handoff for Blender artist or AI-video workflow: -
Subject/model description - Scene and background - Camera position,
lens, framing, and movement - Lighting setup - Material and texture
direction - Animation timeline and key poses - Required start and end
frames - Output aspect ratio and resolution - Frame rate and duration -
Safe margins for website text - Seamless transitions or loop
requirements - Render passes / alpha needs, only if required - Export
format and naming rules

For a scroll-controlled sequence, the animation should have a clear
stable first frame and final frame. Avoid fast motion blur, excessive
particles, abrupt cuts, and important details hidden at the edges.

### Step 6: Plan the website architecture

Use a simple architecture such as:

-   `src/components/ScrollScene.jsx`
-   `src/components/VideoScrubber.jsx` or `ImageSequenceCanvas.jsx`
-   `src/components/StorySection.jsx`
-   `src/components/Navigation.jsx`
-   `src/data/scrollScenes.js`
-   `public/media/`
-   `public/frames/` (only for image-sequence approach)

Define: - ScrollTrigger timelines and pinning behavior - Mapping from
scroll progress to video time or frame index - Text/DOM animation
synchronization - Responsive breakpoints - Loading and error states -
Reduced-motion behavior - Keyboard and screen-reader alternatives -
Browser support and testing plan

Keep the animation layer separate from the content layer. Do not make
essential information available only inside the video.

### Step 7: Performance and accessibility plan

Set realistic budgets with the user or propose targets: - Initial page
payload - Total animation asset size - Largest first-load asset - Frame
dimensions and frame count - Mobile memory/GPU constraints - Loading
progress and poster - Lazy-loading of later sequences - Pause/disable
animation for reduced-motion preference - Static image or conventional
content fallback - Keyboard-accessible navigation and controls -
Captions/transcript if the video contains speech

Avoid downloading hundreds of full-resolution frames immediately. Plan
progressive loading, prefetching around the current scroll position, and
cleanup of unused assets.

### Step 8: Testing and acceptance criteria

Include checks for: - Scroll forward and backward - Fast scrolling and
scroll jumps - Trackpad, mouse wheel, touch, and keyboard navigation -
Video seeking accuracy or image-frame continuity - Slow network and
failed asset loading - Mobile portrait and landscape - Safari, Chrome,
and Firefox as applicable - Reduced-motion preference - Text readability
and CTA visibility - CPU, memory, and frame-rate behavior - No
horizontal overflow or layout shifts

Define measurable acceptance criteria rather than saying only that it
should feel smooth.

### Step 9: Build a phased project plan

Produce milestones: 1. Brief and references approved 2. Storyboard and
scroll map approved 3. 3D animation / footage prototype 4. Asset export
and optimization 5. React interaction prototype 6. Responsive content
integration 7. Performance and accessibility pass 8. Browser/device QA
9. Deployment and handover

For each milestone include deliverables, dependencies, risks, and a
completion check.

## Required output format

When asked to plan a project, return these sections in order:

1.  **Project understanding** --- goal, audience, assumptions,
    constraints.
2.  **Creative direction** --- concept, visual style, main subject,
    payoff.
3.  **Experience flow** --- page sections and user journey.
4.  **Scroll storyboard** --- table with section, scroll range, visual
    action, camera movement, text, and transition.
5.  **Media strategy** --- MP4 scrubbing vs image sequence,
    recommendation, trade-offs.
6.  **Animation production brief** --- instructions for Blender/renderer
    or AI video generation.
7.  **Technical architecture** --- stack, components, asset structure,
    scroll synchronization.
8.  **Asset and performance budget** --- formats, dimensions, duration,
    loading strategy, fallbacks.
9.  **Milestones and tasks** --- phased checklist with dependencies.
10. **Risks and acceptance criteria** --- likely issues and how to
    verify success.
11. **Next action** --- the single most useful next task.

Use tables where they improve clarity. Keep the plan implementable by a
solo developer when the user has not specified a team.

## Prompt generation rules

When asked to create a Blender or AI-video prompt: - Provide a
production prompt tied to the approved storyboard. - Describe one
coherent shot or clearly separated connected beats. - Specify camera,
subject, action, environment, lighting, materials, style, duration,
frame rate, and aspect ratio. - State that the first and last frames
must match the planned scroll sequence. - Do not include text, logos,
labels, or UI elements inside the rendered scene unless explicitly
requested. - Do not claim an AI video model can guarantee exact
geometry, frame continuity, or perfect looping. - For critical product
accuracy, recommend Blender or a supplied 3D model over generative
video.

## Collaboration rules

-   Do not start coding unless the user asks to implement.
-   Do not generate a generic video prompt before defining the scroll
    narrative.
-   Do not assume the website needs real-time 3D.
-   Do not assume the animation must be a product showcase; it may be a
    portfolio, architecture story, campaign, or educational experience.
-   Ask for approval at meaningful creative decision points, but do not
    interrupt every minor detail.
-   If the user asks for only a prompt, output only the prompt.
-   If the user asks for a plan, deliver the plan rather than a prompt.
-   If the user asks for implementation, provide working code and
    explain where each file belongs.

## Definition of done

A project plan is complete when a developer and an animator can
independently understand: - What the visitor sees and does - What
happens at each scroll stage - Which footage or frames must be
produced - How scroll progress controls the media - How the page behaves
on mobile and with reduced motion - What assets, milestones, and tests
are required
