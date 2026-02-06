from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.services.knowledge_base import KnowledgeBase
from app.services.ai_service import AIService

app = FastAPI(title="StudySpark AI: local Edition")

# Initialize our local services
kb = KnowledgeBase()
ai = AIService()

class QueryRequest(BaseModel):
    question: str
    subject: str = "math"

@app.get("/")
async def root():
    return {
        "status": "online", 
        "engine": "Ollama (Llama 3 + mxbai-embed-large)",
        "message": "Otieno is ready to help you locally!"
    }

@app.post("/ask-tutor")
async def ask_tutor(request: QueryRequest):
    try:
        # 1. Search the local KLB notes for context
        context = kb.search_notes(request.question, request.subject)
        
        # 2. Get the response from the local Llama 3 model
        response = ai.get_tutor_response(request.question, context)
        
        return {
            "question": request.question,
            "answer": response,
            "sourced_from_klb": True if context else False
        }
    except Exception as e:
        print(f"❌ Error during request: {e}")
        raise HTTPException(status_code=500, detail=f"AI Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)