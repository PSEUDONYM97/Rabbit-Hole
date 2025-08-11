"""
Simplified test server for Rabbit Hole backend
"""

import asyncio
import json
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

app = FastAPI(title="Rabbit Hole API Test")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "🐰 Rabbit Hole API - Test Mode", "status": "ready"}

@app.get("/health")
async def health_check():
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get("http://localhost:11434/api/tags", timeout=5.0)
            return {"status": "healthy", "ollama": "connected", "models": response.json()}
    except Exception as e:
        return {"status": "unhealthy", "ollama": "disconnected", "error": str(e)}

@app.post("/test-generate")
async def test_generate(data: dict):
    """Test content generation with Qwen2.5:7b"""
    try:
        topic = data.get("topic", "quantum physics")
        depth = data.get("depth", "middle_school")
        mode = data.get("mode", "fact")
        
        # DRAMATICALLY different prompts per depth
        depth_prompts = {
            "elementary": f"""You are explaining {topic} to a curious 8-year-old who loves stories and simple analogies.

Use these guidelines:
- Simple 1-2 syllable words when possible
- Fun comparisons to toys, animals, everyday objects
- Short sentences, lots of excitement!
- Use emojis and fun descriptions
- Explain like it's a magical adventure

Format as markdown with:
- # {topic.title()} - A Cool Discovery! 🎉
- ## What This Means (in simple words)
- ## The Amazing Story
- ## Cool Facts That Will Blow Your Mind! 
- ## Want to Learn More? (list 5+ topics in [[brackets]] like [[stars]] [[planets]] [[rockets]])

Make it 400+ words, full of wonder and excitement!""",

            "middle_school": f"""You are a passionate middle school science teacher explaining {topic} to engaged 12-year-olds.

Use these guidelines:
- Clear explanations with real-world examples
- Some technical terms with simple definitions  
- Analogies to things they know (sports, video games, food)
- Build curiosity with "What if..." questions

Format as markdown with:
- # Understanding {topic.title()}
- ## TL;DR (4-5 key points)
- ## The Science Behind It
- ## Real-World Examples  
- ## Why This Matters
- ## Dive Deeper (list 6+ related topics in [[brackets]])

Make it 500+ words, engaging and informative.""",

            "high_school": f"""You are teaching AP-level students about {topic} with academic rigor but accessible explanations.

Use these guidelines:
- Technical terminology with proper definitions
- Mathematical relationships where relevant
- Historical context and discoveries
- Multiple perspectives and current debates

Format as markdown with:
- # {topic.title()}: Advanced Concepts
- ## Executive Summary  
- ## Theoretical Framework
- ## Mathematical Relationships
- ## Current Research & Debates
- ## Applications & Implications
- ## Further Study (list 7+ advanced topics in [[brackets]])

Make it 600+ words, academically rigorous.""",

            "undergrad": f"""You are a university professor teaching {topic} in an undergraduate course.

Use these guidelines:
- Advanced technical concepts
- Quantitative analysis and equations
- Primary source references
- Critical thinking questions
- Interdisciplinary connections

Format as markdown with:
- # {topic.title()}: University-Level Analysis
- ## Abstract
- ## Theoretical Foundation  
- ## Quantitative Analysis
- ## Current Research Frontiers
- ## Interdisciplinary Connections
- ## Critical Questions
- ## Advanced Topics (list 8+ specialized areas in [[brackets]])

Make it 700+ words, university-level depth.""",

            "phd": f"""You are writing a comprehensive research-level analysis of {topic} for doctoral students and researchers.

Use these guidelines:
- Cutting-edge research and unresolved questions
- Complex mathematical formalism
- Latest experimental results and methodology
- Conflicting theories and debates
- Future research directions

Format as markdown with:
- # {topic.title()}: Research-Level Analysis
- ## Abstract
- ## Theoretical Framework & Mathematical Formalism
- ## Experimental Methodologies
- ## Current Controversies & Open Questions  
- ## Recent Breakthroughs (2020-2025)
- ## Future Research Directions
- ## Specialized Research Areas (list 10+ cutting-edge topics in [[brackets]])

Make it 800+ words, research-level complexity with technical depth."""
        }
        
        prompt = depth_prompts.get(depth, depth_prompts["middle_school"])

        payload = {
            "model": "qwen2.5:7b",
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.8,  # More creative
                "top_p": 0.9,
                "num_ctx": 6144,     # Longer context for verbose content
                "num_predict": 1000  # Allow longer responses
            }
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "http://localhost:11434/api/generate", 
                json=payload,
                timeout=30.0
            )
            result = response.json()
            
            content = result.get("response", "")
            
            # Extract [[links]]
            import re
            links = re.findall(r'\[\[([^\]]+)\]\]', content)
            
            return {
                "topic": topic,
                "content": content,
                "links": list(set(links)),
                "model": "qwen2.5:7b",
                "success": True
            }
            
    except Exception as e:
        return {"error": str(e), "success": False}

@app.post("/test-generate-stream")
async def test_generate_stream(data: dict):
    """Streaming content generation"""
    try:
        topic = data.get("topic", "quantum physics")
        depth = data.get("depth", "middle_school")
        mode = data.get("mode", "fact")
        
        # Use same depth-specific prompts
        depth_prompts = {
            "elementary": f"""You are explaining {topic} to a curious 8-year-old who loves stories and simple analogies.

Use these guidelines:
- Simple 1-2 syllable words when possible
- Fun comparisons to toys, animals, everyday objects  
- Short sentences, lots of excitement!
- Use emojis and fun descriptions
- Explain like it's a magical adventure

Format as markdown with:
- # {topic.title()} - A Cool Discovery! 🎉
- ## What This Means (in simple words)
- ## The Amazing Story
- ## Cool Facts That Will Blow Your Mind!
- ## Want to Learn More? (list 5+ topics in [[brackets]] like [[stars]] [[planets]] [[rockets]])

Make it 400+ words, full of wonder and excitement!""",

            "middle_school": f"""You are a passionate middle school science teacher explaining {topic} to engaged 12-year-olds.

Use these guidelines:
- Clear explanations with real-world examples
- Some technical terms with simple definitions
- Analogies to things they know (sports, video games, food)
- Build curiosity with "What if..." questions

Format as markdown with:
- # Understanding {topic.title()}
- ## TL;DR (4-5 key points)
- ## The Science Behind It
- ## Real-World Examples
- ## Why This Matters  
- ## Dive Deeper (list 6+ related topics in [[brackets]])

Make it 500+ words, engaging and informative.""",

            "high_school": f"""You are teaching AP-level students about {topic} with academic rigor but accessible explanations.

Use these guidelines:
- Technical terminology with proper definitions
- Mathematical relationships where relevant
- Historical context and discoveries
- Multiple perspectives and current debates

Format as markdown with:
- # {topic.title()}: Advanced Concepts
- ## Executive Summary
- ## Theoretical Framework
- ## Mathematical Relationships
- ## Current Research & Debates
- ## Applications & Implications
- ## Further Study (list 7+ advanced topics in [[brackets]])

Make it 600+ words, academically rigorous.""",

            "undergrad": f"""You are a university professor teaching {topic} in an undergraduate course.

Use these guidelines:
- Advanced technical concepts
- Quantitative analysis and equations
- Primary source references
- Critical thinking questions
- Interdisciplinary connections

Format as markdown with:
- # {topic.title()}: University-Level Analysis
- ## Abstract
- ## Theoretical Foundation
- ## Quantitative Analysis
- ## Current Research Frontiers
- ## Interdisciplinary Connections
- ## Critical Questions
- ## Advanced Topics (list 8+ specialized areas in [[brackets]])

Make it 700+ words, university-level depth.""",

            "phd": f"""You are writing a comprehensive research-level analysis of {topic} for doctoral students and researchers.

Use these guidelines:
- Cutting-edge research and unresolved questions
- Complex mathematical formalism
- Latest experimental results and methodology
- Conflicting theories and debates
- Future research directions

Format as markdown with:
- # {topic.title()}: Research-Level Analysis
- ## Abstract
- ## Theoretical Framework & Mathematical Formalism
- ## Experimental Methodologies  
- ## Current Controversies & Open Questions
- ## Recent Breakthroughs (2020-2025)
- ## Future Research Directions
- ## Specialized Research Areas (list 10+ cutting-edge topics in [[brackets]])

Make it 800+ words, research-level complexity with technical depth."""
        }
        
        prompt = depth_prompts.get(depth, depth_prompts["middle_school"])
        
        payload = {
            "model": "qwen2.5:7b",
            "prompt": prompt,
            "stream": True,
            "options": {
                "temperature": 0.8,
                "top_p": 0.9,
                "num_ctx": 6144,
                "num_predict": 1000
            }
        }
        
        async def generate_stream():
            async with httpx.AsyncClient(timeout=60.0) as client:
                async with client.stream(
                    "POST", 
                    "http://localhost:11434/api/generate", 
                    json=payload
                ) as response:
                    async for chunk in response.aiter_lines():
                        if chunk:
                            try:
                                data = json.loads(chunk)
                                if "response" in data:
                                    content_chunk = data["response"]
                                    yield f"data: {json.dumps({'content': content_chunk, 'done': data.get('done', False)})}\n\n"
                                    
                                    if data.get('done', False):
                                        break
                                        
                            except json.JSONDecodeError:
                                continue
                                
        return StreamingResponse(
            generate_stream(),
            media_type="text/plain",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
            }
        )
        
    except Exception as e:
        async def error_stream():
            yield f"data: {json.dumps({'error': str(e), 'done': True})}\n\n"
        return StreamingResponse(error_stream(), media_type="text/plain")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("test_server:app", host="127.0.0.1", port=8000, reload=True)