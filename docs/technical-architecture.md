# Technical Architecture - Deep in the Rabbit Hole

## System Overview

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Frontend  │───▶│   Backend   │───▶│  Database   │
│  React SPA  │    │   FastAPI   │    │ PostgreSQL  │
└─────────────┘    └─────────────┘    └─────────────┘
       │                   │                   │
       │                   ▼                   │
       │           ┌─────────────┐             │
       │           │    Cache    │             │
       │           │    Redis    │             │
       │           └─────────────┘             │
       │                   │                   │
       ▼                   ▼                   ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  CDN/Static │    │ LLM Gateway │    │   Vector    │
│ Cloudflare  │    │  OpenAI     │    │  pgvector   │
└─────────────┘    └─────────────┘    └─────────────┘
```

## Frontend Architecture (React + Vite)

### Component Structure
```
src/
├── components/
│   ├── core/
│   │   ├── SearchInput.tsx       # Main search interface
│   │   ├── DepthSlider.tsx       # 5yo → PhD complexity control
│   │   ├── ModeToggle.tsx        # Fact/Story/Build modes
│   │   └── SurfaceButton.tsx     # Return to origin
│   ├── node/
│   │   ├── NodeContent.tsx       # Main article display
│   │   ├── NodeLinks.tsx         # Clickable term highlighting
│   │   ├── NodeHistory.tsx       # Breadcrumb navigation
│   │   └── NodeLoader.tsx        # Streaming content display
│   ├── map/
│   │   ├── MiniMap.tsx           # Corner navigation widget
│   │   ├── FullMap.tsx           # Interactive knowledge graph
│   │   ├── JourneyStats.tsx      # Time, nodes, depth metrics
│   │   └── GraphRenderer.tsx     # D3.js visualization
│   └── layout/
│       ├── Header.tsx            # Top navigation
│       ├── Sidebar.tsx           # Controls panel
│       └── MobileNav.tsx         # Mobile-first navigation
├── hooks/
│   ├── useNodeGeneration.tsx     # AI content streaming
│   ├── useJourneyTracking.tsx    # Path history management
│   ├── useDepthTransform.tsx     # Real-time complexity adjustment
│   └── usePersonalization.tsx    # User preference learning
├── services/
│   ├── api.ts                    # Backend communication
│   ├── nodeParser.ts             # Content structure parsing
│   ├── linkExtractor.ts          # [[term]] identification
│   └── graphBuilder.ts           # Journey visualization data
└── state/
    ├── journeySlice.ts           # Current exploration state
    ├── nodeSlice.ts              # Content cache management
    └── userSlice.ts              # Preferences & history
```

### Key Frontend Features

**Real-Time Depth Transformation**
```typescript
// useDepthTransform.tsx
const useDepthTransform = (content: string, targetDepth: DepthLevel) => {
  const [transformedContent, setTransformedContent] = useState(content);
  
  useEffect(() => {
    const transformContent = async () => {
      const stream = await api.transformDepth(content, targetDepth);
      // Stream new content with smooth transitions
      handleStreamingResponse(stream, setTransformedContent);
    };
    transformContent();
  }, [targetDepth]);
  
  return transformedContent;
};
```

**Link Detection & Generation**
```typescript
// linkExtractor.ts
export const extractLinks = (content: string): LinkMetadata[] => {
  const linkPattern = /\[([^\]]+)\]/g;
  const matches = [...content.matchAll(linkPattern)];
  
  return matches.map(match => ({
    term: match[1],
    position: match.index,
    context: getContext(content, match.index, 50),
    relevanceScore: calculateRelevance(match[1], content)
  }));
};
```

## Backend Architecture (FastAPI)

### API Structure
```
app/
├── main.py                  # FastAPI application & middleware
├── routers/
│   ├── nodes.py             # Content generation endpoints
│   ├── journey.py           # Journey tracking & navigation  
│   ├── search.py            # Initial topic search
│   └── personalization.py   # User preference learning
├── services/
│   ├── llm_service.py       # OpenAI integration & prompting
│   ├── content_generator.py # Node creation logic
│   ├── link_analyzer.py     # Term extraction & relevance
│   ├── depth_transformer.py # Complexity adjustment
│   └── memory_service.py    # User journey persistence
├── models/
│   ├── node.py              # Node data structures
│   ├── journey.py           # User path tracking
│   ├── user.py              # Personalization data
│   └── content.py           # Generated content schemas
├── core/
│   ├── prompts.py           # LLM prompt templates
│   ├── cache.py             # Redis caching layer
│   └── config.py            # Environment configuration
└── utils/
    ├── text_processing.py   # Content parsing utilities
    ├── similarity.py        # Vector similarity calculations
    └── validators.py        # Input sanitization
```

### Core API Endpoints

```python
# /api/v1/nodes
POST   /generate          # Create new node from topic
POST   /transform-depth    # Adjust complexity level
POST   /change-mode       # Switch Fact/Story/Build
GET    /links/{node_id}    # Get available connections

# /api/v1/journey  
POST   /start             # Begin new exploration
POST   /navigate          # Move to connected node  
GET    /history           # Get journey path
POST   /bookmark          # Save current position
GET    /stats             # Journey metrics

# /api/v1/search
GET    /suggest           # Topic autocompletion
POST   /similar          # Find related journeys
GET    /popular          # Trending starting points
```

### Content Generation Service

```python
# services/content_generator.py
class ContentGenerator:
    def __init__(self):
        self.llm_service = LLMService()
        self.link_analyzer = LinkAnalyzer()
    
    async def generate_node(self, topic: str, depth: DepthLevel, 
                          mode: ContentMode, context: JourneyContext) -> Node:
        # Build context-aware prompt
        prompt = self.build_prompt(topic, depth, mode, context)
        
        # Stream content generation
        content_stream = await self.llm_service.generate_stream(prompt)
        
        # Extract and validate links as content streams
        links = []
        async for chunk in content_stream:
            if potential_links := self.link_analyzer.extract_from_chunk(chunk):
                links.extend(potential_links)
                
        return Node(
            topic=topic,
            content=content,
            links=self.link_analyzer.validate_links(links),
            depth=depth,
            mode=mode,
            metadata=NodeMetadata(
                generation_time=time.time(),
                context_size=len(context.previous_nodes),
                link_count=len(links)
            )
        )
```

## Database Schema (PostgreSQL + pgvector)

```sql
-- Core Tables
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    created_at TIMESTAMP DEFAULT NOW(),
    preferences JSONB,
    total_nodes_visited INTEGER DEFAULT 0
);

CREATE TABLE journeys (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    started_at TIMESTAMP DEFAULT NOW(),
    last_active TIMESTAMP DEFAULT NOW(),
    origin_topic TEXT,
    current_node_id UUID,
    total_nodes INTEGER DEFAULT 0,
    total_time_seconds INTEGER DEFAULT 0,
    metadata JSONB
);

CREATE TABLE nodes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    topic TEXT NOT NULL,
    content TEXT NOT NULL,
    depth_level depth_enum NOT NULL,
    content_mode mode_enum NOT NULL,
    links JSONB,                    -- Array of link objects
    embedding VECTOR(1536),         -- OpenAI embedding
    created_at TIMESTAMP DEFAULT NOW(),
    generation_metadata JSONB
);

CREATE TABLE journey_paths (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    journey_id UUID REFERENCES journeys(id),
    node_id UUID REFERENCES nodes(id),
    position INTEGER,               -- Order in journey
    visited_at TIMESTAMP DEFAULT NOW(),
    time_spent_seconds INTEGER,
    came_from_node_id UUID REFERENCES nodes(id)
);

-- Indexes for performance
CREATE INDEX idx_nodes_embedding ON nodes USING ivfflat (embedding vector_cosine_ops);
CREATE INDEX idx_nodes_topic ON nodes USING gin(to_tsvector('english', topic));
CREATE INDEX idx_journey_paths_journey ON journey_paths(journey_id, position);
```

## Caching Strategy (Redis)

```python
# cache keys and TTLs
CACHE_KEYS = {
    'node_content': 'node:{topic}:{depth}:{mode}',        # TTL: 24h
    'node_links': 'links:{node_id}',                      # TTL: 24h  
    'user_journey': 'journey:{user_id}:{journey_id}',     # TTL: 7d
    'popular_topics': 'popular:topics',                   # TTL: 1h
    'similar_nodes': 'similar:{node_id}:top10',           # TTL: 6h
    'user_preferences': 'prefs:{user_id}',                # TTL: 30d
}

# Hot path caching for sub-2s response
class NodeCache:
    async def get_or_generate(self, topic: str, depth: DepthLevel, 
                            mode: ContentMode) -> Node:
        cache_key = f"node:{topic}:{depth}:{mode}"
        
        if cached := await redis.get(cache_key):
            return Node.parse_raw(cached)
            
        # Generate and cache
        node = await self.content_generator.generate_node(topic, depth, mode)
        await redis.setex(cache_key, 86400, node.json())  # 24h cache
        return node
```

## Performance Optimizations

### Streaming Architecture
- **Content Streaming**: Display content as it generates (like ChatGPT)
- **Link Extraction**: Identify clickable terms during content generation
- **Preemptive Caching**: Cache likely next nodes based on user patterns

### Vector Search
- **Semantic Similarity**: Find related nodes using pgvector
- **Journey Recommendations**: Suggest connections based on exploration history
- **Content Clustering**: Group similar topics for better navigation

### Edge Caching
- **Static Assets**: Serve UI from CDN (Cloudflare)
- **Popular Nodes**: Cache frequently accessed content at edge
- **Geographic Distribution**: Reduce latency globally

## Scalability Considerations

### Horizontal Scaling
```yaml
# Docker Compose scaling
services:
  api:
    build: .
    deploy:
      replicas: 3
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
      
  postgres:
    image: pgvector/pgvector:pg15
    deploy:
      replicas: 1  # Single writer
      
  redis:
    image: redis:7-alpine
    deploy:
      replicas: 1
```

### Database Partitioning
- **Journey Partitioning**: Partition by user_id or date
- **Node Partitioning**: Partition by topic hash for even distribution
- **Read Replicas**: Separate read/write workloads

This architecture prioritizes **speed, scalability, and user experience** - enabling the frictionless exploration that makes rabbit holes addictive.