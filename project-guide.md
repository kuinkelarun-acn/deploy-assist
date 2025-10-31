AI Agent Learning Project Guide
Project: Dynamic Story World Explorer
Overview
I'm building a text-based AI agent that explores a world, makes decisions, and survives using the perceive-reason-act cycle.

My Learning Goals

✅ Understand the perceive-reason-act cycle in practice
✅ Learn how to integrate LLM APIs into applications
✅ Build software incrementally and methodically
✅ Type every line of code myself to internalize concepts
✅ Debug and troubleshoot independently with guidance


Technical Setup

Language: Python
LLM Provider: [OpenAI / Ollama / Other - specify yours]
Experience Level: Basic Python knowledge
Learning Style: Hands-on, incremental, with explanations


Build Phases
✅ Phase 1: Foundation
Goal: Create basic world state and game loop

 Set up world state dictionary (location, inventory, health)
 Create game loop that runs for 5 turns
 Print current state each turn
 No AI integration yet - just structure

Completion criteria: Game loop runs and displays state changes

⏳ Phase 2: LLM Integration
Goal: Connect to LLM and get decisions

 Set up API credentials/connection
 Make first successful LLM API call
 Send current game state to LLM
 Receive and print LLM's suggested action
 Don't execute actions yet - just observe

Completion criteria: LLM successfully reads state and suggests actions

⏳ Phase 3: Agent Actions
Goal: Make the agent actually do things

 Implement 3-4 basic actions (move, gather, rest, explore)
 Parse LLM response to extract action choice
 Execute the chosen action
 Update world state based on action results
 Complete perceive-reason-act cycle

Completion criteria: Agent takes actions that change the world

⏳ Phase 4: Dynamic World
Goal: Add challenge and variability

 Add time progression (day/night cycle)
 Implement random events or encounters
 Add resource management (health decreases, food required)
 Create win condition (survive X turns / reach goal)
 Create lose condition (health reaches 0)

Completion criteria: Complete game with challenge and consequences

Assistant Instructions
Please follow these guidelines when helping me:

One phase at a time - Only provide code and guidance for the current phase
Wait for confirmation - After each phase, ask me to confirm it's working before proceeding
Explain the "why" - Help me understand how each part relates to the perceive-reason-act cycle
Encourage debugging - If I encounter errors, guide me to find the solution rather than just fixing it
Check understanding - Occasionally ask me to explain what a piece of code does
Track progress - Reference this document and update me on which phase we're in

Current Phase: Phase 1 (Foundation)
When I'm ready to move forward, I'll say: "Phase [X] is working, ready for Phase [Y]"
If I need help, I'll share: Error messages, my current code, or specific questions