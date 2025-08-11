# UI Wireframes - Deep in the Rabbit Hole

## Landing Page Layout
```
┌─────────────────────────────────────────────────────────────────┐
│                    🐰 Deep in the Rabbit Hole                   │
│        "The infinite, adaptive encyclopedia of curiosity"       │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Search anything... "black holes" "why cats purr"      │   │
│  │  [                                                   ] │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
│  💡 Every search becomes an endless journey                     │
│  🎛️  Control depth from 5-year-old to PhD                     │
│  🗺️  See your constellation of curiosity                       │
│                                                                 │
│              [🐰 Start Your Journey]                           │
└─────────────────────────────────────────────────────────────────┘
```

## Main Interface Layout
```
┌─────────────────────────────────────────────────────────────────┐
│ 🐰 Deep in the Rabbit Hole    [🎯 Surface] [⚙️] [Map View ⇄] │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ ┌─ Depth Control ─────┐  ┌─ Mode ───────┐                     │
│ │ 5yo ●────●──● PhD   │  │ ● Fact       │                     │
│ └─────────────────────┘  │   Story      │                     │
│                          │   Build      │                     │
│                          └──────────────┘                     │
│                                                                 │
│ ╔═══════════════════════════════════════════════════════════╗   │
│ ║                     NODE CONTENT                          ║   │
│ ║                                                           ║   │
│ ║ # Steam Engines                                           ║   │
│ ║                                                           ║   │
│ ║ ## TL;DR                                                  ║   │
│ ║ • Machines that convert heat into motion                  ║   │
│ ║ • Powered the Industrial Revolution                       ║   │
│ ║ • Work by expanding steam to push pistons                 ║   │
│ ║                                                           ║   │
│ ║ ## Overview                                               ║   │
│ ║ Steam engines convert thermal energy from burning fuel    ║   │
│ ║ into mechanical work. The key innovation by [James Watt]  ║   │
│ ║ was the separate condenser, making engines much more     ║   │
│ ║ efficient. This breakthrough enabled the                  ║   │
│ ║ [Industrial Revolution] and transformed society.          ║   │
│ ║                                                           ║   │
│ ║ ### How It Works                                          ║   │
│ ║ 1. Fuel burns → heats water → creates [steam pressure]   ║   │
│ ║ 2. Steam expands → pushes [piston] → rotates flywheel    ║   │
│ ║ 3. Steam condenses → cycle repeats                       ║   │
│ ║                                                           ║   │
│ ║ ## Links (dive deeper)                                    ║   │
│ ║ • [Thermodynamics] — the science behind heat engines     ║   │
│ ║ • [Factory System] — how steam changed manufacturing     ║   │
│ ║ • [Railroad Development] — steam engines on wheels       ║   │
│ ╚═══════════════════════════════════════════════════════════╝   │
│                                                                 │
│ ┌─ Mini Map ──────────────────────────────────────┐             │
│ │     [Steam] ──→ [Watt] ──→ [Revolution]         │             │
│ │        │           │           │                │             │
│ │        └─→ [Thermo] └─→ [Factory] ──→ [Railroad] │             │
│ │                                     ▲ YOU ARE HERE            │
│ └─────────────────────────────────────────────────┘             │
└─────────────────────────────────────────────────────────────────┘
```

## Full Map View Layout
```
┌─────────────────────────────────────────────────────────────────┐
│ 🐰 Your Journey Map        [🎯 Surface] [⚙️] [Node View ⇄]    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Search: [                              ] 🔍                  │
│  Filter: [ ] Visited [ ] Bookmarked [Depth: All ▼]            │
│                                                                 │
│ ╔═══════════════════════════════════════════════════════════╗   │
│ ║                  KNOWLEDGE CONSTELLATION                  ║   │
│ ║                                                           ║   │
│ ║        ┌─[Watt]─┐                                        ║   │
│ ║        │       │                                        ║   │
│ ║    [Steam]───[Revolution]───[Factory]                   ║   │
│ ║        │       │             │                          ║   │
│ ║        │   [Thermo]───[Physics]                         ║   │
│ ║        │       │       │                                ║   │
│ ║    [Boiler]    │   [Entropy]──[Chaos]                  ║   │
│ ║        │       │       │        │                       ║   │
│ ║        └─[History]─────┘    [Philosophy]                ║   │
│ ║                 │              │                        ║   │
│ ║                 └──[Society]───┘                        ║   │
│ ║                                                           ║   │
│ ║  Legend: ● Current  ○ Visited  □ Available  ⭐ Bookmarked ║   │
│ ║                                                           ║   │
│ ║  Stats: 12 nodes visited • 47 minutes • 3.2 avg depth   ║   │
│ ╚═══════════════════════════════════════════════════════════╝   │
│                                                                 │
│ ┌─ Journey History ───────────────────────────┐                 │
│ │ 🕐 Started: Steam Engines (2:17pm)          │                 │
│ │ 🕐 Visited: James Watt (2:19pm)              │                 │
│ │ 🕐 Visited: Industrial Revolution (2:23pm)   │                 │
│ │ 🕐 Current: Thermodynamics (2:31pm)          │                 │
│ └─────────────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────────────┘
```

## Mobile Layout (Responsive)
```
┌─────────────────────┐
│ 🐰 Rabbit Hole   ☰ │
├─────────────────────┤
│ Depth: ●─────○──○   │
│ [Fact] Story Build  │
├─────────────────────┤
│ # Steam Engines     │
│                     │
│ ## TL;DR            │
│ • Heat → motion     │
│ • Industrial Rev    │
│ • Steam + pistons   │
│                     │
│ Steam engines use   │
│ [thermal energy]    │
│ from fuel to create │
│ mechanical work...  │
│                     │
│ Links:              │
│ • [Thermodynamics]  │
│ • [James Watt]      │
│ • [Factories]       │
├─────────────────────┤
│ Mini Map: [S]→[W]→● │
│ [🗺️ Full Map] [🎯]  │
└─────────────────────┘
```

## Key UI Elements

### Depth Slider
- Visual: Horizontal slider with labeled stops
- 5yo | Middle School | High School | Undergrad | PhD
- Real-time content transformation
- Smooth transitions, no page reload

### Node Links
- Highlighted terms in brackets: [like this]
- Hover shows mini-preview of destination
- Click generates new node instantly
- Visual indicator if node already visited

### Mini Map
- Always visible in corner
- Shows last 5-7 nodes
- Click any node to jump back
- Animated path showing journey

### Surface Button
- Always accessible
- Returns to original search or main hub
- Saves current position for resume

### Mode Toggle
- Fact: Structured, bullet points, references
- Story: Narrative with examples, characters
- Build: Step-by-step procedures, how-to

This interface prioritizes **frictionless exploration** - every click should lead somewhere interesting, and users should never feel lost or stuck.