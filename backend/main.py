"""
FastAPI Backend for Deep in the Rabbit Hole
Powers dynamic content generation using Ollama + Qwen2.5:7b
"""

import re
import json
import httpx
from typing import List, Dict, Optional, Literal
from enum import Enum
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import uvicorn

app = FastAPI(
    title="Rabbit Hole API",
    description="AI-powered infinite learning platform",
    version="0.1.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ollama configuration
OLLAMA_BASE_URL = "http://localhost:11434"
MODEL_NAME = "qwen2.5:7b"

# Content generation models
class DepthLevel(str, Enum):
    ELEMENTARY = "elementary"
    MIDDLE_SCHOOL = "middle_school"  
    HIGH_SCHOOL = "high_school"
    UNDERGRAD = "undergrad"
    PHD = "phd"

class ContentMode(str, Enum):
    FACT = "fact"
    STORY = "story"
    BUILD = "build"

class GenerateRequest(BaseModel):
    topic: str
    depth: DepthLevel = DepthLevel.MIDDLE_SCHOOL
    mode: ContentMode = ContentMode.FACT
    context: Optional[List[str]] = []

class NodeContent(BaseModel):
    topic: str
    content: str
    links: List[str]
    depth: DepthLevel
    mode: ContentMode
    generation_time: float

class RabbitHolePrompts:
    """Optimized prompts based on your research findings"""
    
    @staticmethod
    def get_system_prompt(depth: DepthLevel, mode: ContentMode) -> str:
        depth_instructions = {
            DepthLevel.ELEMENTARY: "Explain as if teaching a curious 8-year-old. Use simple words, fun analogies, and avoid complex concepts.",
            DepthLevel.MIDDLE_SCHOOL: "Explain at a middle school level. Use clear examples and moderate vocabulary.",
            DepthLevel.HIGH_SCHOOL: "Use high school level complexity. Include some technical terms with explanations.",
            DepthLevel.UNDERGRAD: "University undergraduate level. Include technical concepts and some academic rigor.",
            DepthLevel.PHD: "Graduate/research level. Use technical terminology and advanced concepts freely."
        }
        
        mode_instructions = {
            ContentMode.FACT: "Present information in a structured, factual format with bullet points and clear sections.",
            ContentMode.STORY: "Tell it as an engaging narrative with characters, examples, and storytelling elements.",
            ContentMode.BUILD: "Focus on step-by-step procedures, how-to guides, and practical implementation."
        }
        
        return f"""You are an expert educator creating content for "Deep in the Rabbit Hole" - an infinite learning platform.

DEPTH LEVEL: {depth_instructions[depth]}

CONTENT MODE: {mode_instructions[mode]}

FORMAT REQUIREMENTS:
- Use markdown formatting with proper headers (# ## ###)
- Include a "## TL;DR" section with 3-4 key bullet points
- Mark interesting related topics with [[double brackets]] like [[quantum mechanics]] or [[photosynthesis]]
- These [[bracketed terms]] become clickable links to explore deeper
- End with a "## Links (dive deeper)" section listing 3-4 [[related topics]]

STYLE:
- Engaging and curiosity-sparking
- Accurate and educational
- Encourage further exploration
- Match the specified depth and mode exactly"""

    @staticmethod 
    def get_user_prompt(topic: str, context: List[str] = None) -> str:
        context_str = ""
        if context:
            context_str = f"\nContext from previous exploration: {', '.join(context[-3:])}"
            
        return f"""Generate comprehensive educational content about: {topic}{context_str}

Make it fascinating and full of connections to other topics. Remember to use [[double brackets]] around terms that would make interesting rabbit holes to explore further."""

class ContentGenerator:
    def __init__(self):
        self.client = httpx.AsyncClient()
    
    async def generate_content(self, request: GenerateRequest) -> Dict:
        """Generate content using Qwen2.5:7b via Ollama"""
        
        system_prompt = RabbitHolePrompts.get_system_prompt(request.depth, request.mode)
        user_prompt = RabbitHolePrompts.get_user_prompt(request.topic, request.context)
        
        payload = {
            "model": MODEL_NAME,
            "prompt": f"{system_prompt}\n\nHuman: {user_prompt}\n\nAssistant:",
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "num_ctx": 4096
            }
        }
        
        try:
            response = await self.client.post(f"{OLLAMA_BASE_URL}/api/generate", json=payload)
            response.raise_for_status()
            
            result = response.json()
            content = result.get("response", "")
            
            # Extract [[links]] from content
            links = self.extract_links(content)
            
            return {
                "content": content,
                "links": links,
                "model_used": MODEL_NAME,
                "success": True
            }
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Content generation failed: {str(e)}")
    
    async def generate_streaming(self, request: GenerateRequest):
        """Stream content generation for real-time display"""
        
        system_prompt = RabbitHolePrompts.get_system_prompt(request.depth, request.mode)
        user_prompt = RabbitHolePrompts.get_user_prompt(request.topic, request.context)
        
        payload = {
            "model": MODEL_NAME,
            "prompt": f"{system_prompt}\n\nHuman: {user_prompt}\n\nAssistant:",
            "stream": True,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "num_ctx": 4096
            }
        }
        
        try:
            async with self.client.stream(
                "POST", f"{OLLAMA_BASE_URL}/api/generate", json=payload
            ) as response:
                response.raise_for_status()
                
                async for chunk in response.aiter_lines():
                    if chunk:
                        data = json.loads(chunk)
                        if "response" in data:
                            yield f"data: {json.dumps({'content': data['response'], 'done': data.get('done', False)})}\n\n"
                        
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e), 'done': True})}\n\n"
    
    def extract_links(self, content: str) -> List[str]:
        """Extract [[linked terms]] from content"""
        pattern = r'\[\[([^\]]+)\]\]'
        matches = re.findall(pattern, content)
        return list(set(matches))  # Remove duplicates

# Global content generator
generator = ContentGenerator()

@app.get("/")
async def root():
    return {
        "message": "🐰 Deep in the Rabbit Hole API",
        "model": MODEL_NAME,
        "status": "ready"
    }

@app.get("/health")
async def health_check():
    """Check if Ollama is available"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{OLLAMA_BASE_URL}/api/tags")
            return {"status": "healthy", "ollama": "connected"}
    except:
        return {"status": "unhealthy", "ollama": "disconnected"}

@app.post("/generate", response_model=NodeContent)
async def generate_content(request: GenerateRequest):
    """Generate rabbit hole content"""
    import time
    start_time = time.time()
    
    result = await generator.generate_content(request)
    generation_time = time.time() - start_time
    
    return NodeContent(
        topic=request.topic,
        content=result["content"],
        links=result["links"],
        depth=request.depth,
        mode=request.mode,
        generation_time=generation_time
    )

@app.post("/generate/stream")
async def generate_content_stream(request: GenerateRequest):
    """Stream rabbit hole content generation"""
    return StreamingResponse(
        generator.generate_streaming(request),
        media_type="text/plain",
        headers={"Cache-Control": "no-cache"}
    )

@app.get("/models")
async def get_available_models():
    """Get available Ollama models"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{OLLAMA_BASE_URL}/api/tags")
            return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch models: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0", 
        port=8000,
        reload=True,
        log_level="info"
    )