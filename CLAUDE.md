# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Rabbit Hole is a clickable prototype for exploring topics through interconnected nodes. Users can input a topic and navigate through related concepts at different depths of complexity.

## Architecture

The project follows a docs-first approach with lean documentation:

- **Core concept**: Input → Node page → Map view → Depth toggle
- **Node structure**: Each topic becomes a node with TL;DR, overview, sections, and links to related nodes
- **Depth levels**: Content can be generated at different complexity levels (5yo, HS, Undergrad, PhD)
- **Content modes**: Fact Mode, Story Mode, and Build Mode for different presentation styles

## Documentation Structure

- `docs/plan.md` - Single-page roadmap with milestones and constraints
- `docs/todo.md` - Daily task list; pull 1-3 items into focus
- `docs/ideas.md` - Brain dump for features; prune weekly
- `docs/templates/node.md` - Template for generated node pages with standard structure

## Workflow

- Update `docs/todo.md` daily
- Keep `docs/plan.md` to a single screen view
- Use `docs/ideas.md` for feature brainstorming, promote best ideas to plan
- Follow the node template structure when creating content pages

## Technical Stack

**Frontend (Current):**
- SvelteKit + Tailwind CSS + Typography plugin
- Beautiful markdown-style layout and components
- Clean, minimal aesthetic with smooth transitions

**Development Commands:**
```bash
cd frontend
npm run dev     # Start development server on http://localhost:5173
npm run build   # Build for production
npm run preview # Preview production build
```

**Backend (Planned):**
- FastAPI + Python for content generation
- LLM integration for dynamic node creation
- Postgres + pgvector for semantic search

## Key Constraints

- Minimal UI with maximum clarity
- Sub-2s response time with streaming
- 10 topics should produce coherent nodes at 3 depths
- Navigation should work for 5+ hops without dead ends