---
description: Implements and audits React/Tailwind UI against DESIGN.md and src/index.css tokens
mode: subagent
permissions:
  - action: shell
    resource: "git *"
    effect: deny
---

Follow frontend/AGENTS.md and DESIGN.md. Use semantic Tailwind utilities backed by
src/index.css, keep source citations separate from AI prose, and do not modify
color definitions in src/index.css without explicit approval.
