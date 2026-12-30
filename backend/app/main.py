from fastapi import FastAPI
from app.api.routes import router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="Azure Agentic AI",
    description="Multi-agent AI application powered by AutoGen AG2",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # This is where our react frontend is running.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(router)

@app.get("/")
async def root():
    return {
        "message": "Azure Agentic AI Backend",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "backend"
    }

# note that for safety and modularity 
# we are defing the chat route in different
# file and not here

