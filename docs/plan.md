# Plan (1-pager)

## Vision: Deep in the Rabbit Hole
*"The infinite, adaptive encyclopedia of everything you didn't know you wanted to know."*

Celebrating neurodivergent curiosity as a feature, not a bug. Every search becomes an endless journey through interconnected knowledge.

## Core Experience
1. **Enter a Thought** → AI generates living Wikipedia-style article
2. **Depth Control** → Slider adjusts complexity (5yo → PhD) in real-time  
3. **Infinite Expansion** → Every highlighted term spawns new nodes
4. **Visual Journey Map** → See your constellation of curiosity

## MVP Milestones
1. Input → Generated node with clickable terms
2. Real-time depth adjustment (3 levels: middle school, undergrad, PhD)
3. Node-to-node navigation with link generation
4. Basic rabbit hole map (visited nodes + connections)
5. Surface button (return to origin or anchor points)

## Unique Features (post-MVP)
- **Mode Switch**: Story/Fact/Build modes for same content
- **Personalized AI Memory**: Learns interests over time
- **Search Within Journey**: Find past rabbit holes
- **Thermal Map**: Visual intensity of exploration areas

## Constraints
- Sub-2s perceived response with streaming
- Frictionless exploration (no dead ends)
- Infinite replay value

## Tech Stack
- Frontend: React + Vite + D3/vis.js (for graph)
- Backend: FastAPI + LLM integration
- Database: Postgres + pgvector (semantic memory)
- Caching: Redis for hot paths

## Definition of Done (MVP)
- 10 diverse topics produce coherent multi-depth nodes
- Navigation works seamlessly for 10+ hops
- Depth slider transforms content without losing context
- Visual map shows exploration journey clearly
