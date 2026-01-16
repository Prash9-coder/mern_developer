from fastapi import FastAPI, WebSocket, WebSocketDisconnect, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, List, Dict
from contextlib import asynccontextmanager
import asyncio
import uuid
import traceback
import queue

from orchestrator import MERNStackOrchestrator
from config.settings import settings

# ------------------------------------------------------------------
# GLOBAL STATE
# ------------------------------------------------------------------

active_builds: Dict[str, dict] = {}
progress_queue: "queue.Queue[dict]" = queue.Queue()

# ------------------------------------------------------------------
# WEBSOCKET MANAGER
# ------------------------------------------------------------------

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.lock = asyncio.Lock()

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        async with self.lock:
            self.active_connections.append(websocket)
        print(f"✅ [WS] Client connected | Total: {len(self.active_connections)}")

    async def disconnect(self, websocket: WebSocket):
        async with self.lock:
            if websocket in self.active_connections:
                self.active_connections.remove(websocket)
        print(f"❌ [WS] Client disconnected | Total: {len(self.active_connections)}")

    async def broadcast(self, message: dict):
        async with self.lock:
            connections = list(self.active_connections)

        if not connections:
            return

        dead = []
        for ws in connections:
            try:
                await ws.send_json(message)
            except Exception as e:
                print(f"⚠️ [WS] Failed to send: {e}")
                dead.append(ws)

        for ws in dead:
            await self.disconnect(ws)

manager = ConnectionManager()

# ------------------------------------------------------------------
# BACKGROUND BROADCASTER
# ------------------------------------------------------------------

async def websocket_broadcaster():
    """Continuously broadcast messages from queue"""
    print("🚀 [WS] Broadcaster started")
    loop = asyncio.get_running_loop()
    
    while True:
        try:
            data = await loop.run_in_executor(None, progress_queue.get)
            print(f"📤 [WS] Broadcasting: {data.get('type', 'unknown')}")
            await manager.broadcast(data)
        except Exception as e:
            print(f"❌ [WS] Broadcaster error: {e}")
            await asyncio.sleep(0.1)

# ------------------------------------------------------------------
# LIFESPAN (NEW WAY - No deprecation warning)
# ------------------------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):
    # STARTUP
    print("\n" + "="*70)
    print("🚀 MERN AI Backend Starting...")
    print("="*70)
    
    settings.ensure_directories()
    
    print(f"📁 Projects: {settings.GENERATED_PROJECTS_DIR}")
    print(f"📁 Workspace: {settings.WORKSPACE_DIR}")
    print(f"🌐 API: http://{settings.API_HOST}:{settings.API_PORT}")
    print(f"🔌 WebSocket: ws://{settings.API_HOST}:{settings.API_PORT}/ws")
    print(f"📚 Docs: http://{settings.API_HOST}:{settings.API_PORT}/docs")
    
    # Start broadcaster
    broadcaster_task = asyncio.create_task(websocket_broadcaster())
    
    print("="*70 + "\n")
    
    yield  # App runs here
    
    # SHUTDOWN
    print("\n🛑 Shutting down...")
    broadcaster_task.cancel()
    
    for project_id, build in list(active_builds.items()):
        orch = build.get("orchestrator")
        if orch:
            try:
                orch.cleanup()
            except Exception:
                pass
    
    print("✅ Shutdown complete\n")

# ------------------------------------------------------------------
# APP INIT
# ------------------------------------------------------------------

app = FastAPI(
    title="MERN Stack AI Developer",
    description="AI-powered MERN stack project generator",
    version="1.0.0",
    lifespan=lifespan
)

# ------------------------------------------------------------------
# CORS - FIXED! (No credentials with wildcard)
# ------------------------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=False,  # IMPORTANT: Must be False when using "*"
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------------------------------------------------
# MODELS
# ------------------------------------------------------------------

class ProjectRequest(BaseModel):
    prompt: str
    language: str = "en"
    options: Optional[dict] = {}

class ProjectResponse(BaseModel):
    success: bool
    project_id: Optional[str] = None
    message: str
    data: Optional[dict] = None

# ------------------------------------------------------------------
# ROUTES
# ------------------------------------------------------------------

@app.get("/")
async def root():
    return {
        "message": "MERN Stack AI Developer API",
        "status": "running",
        "websocket": f"ws://127.0.0.1:{settings.API_PORT}/ws",
        "docs": f"http://127.0.0.1:{settings.API_PORT}/docs"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "active_builds": len(active_builds),
        "websocket_connections": len(manager.active_connections)
    }

# ------------------------------------------------------------------
# BUILD API
# ------------------------------------------------------------------

@app.post("/api/build", response_model=ProjectResponse)
async def build_project(request: ProjectRequest, background_tasks: BackgroundTasks):
    if not request.prompt.strip():
        return ProjectResponse(success=False, message="Prompt is required")

    project_id = str(uuid.uuid4())
    orchestrator = MERNStackOrchestrator()

    active_builds[project_id] = {
        "status": "building",
        "prompt": request.prompt,
        "orchestrator": orchestrator,
        "result": None,
        "error": None
    }

    background_tasks.add_task(run_build, project_id, request.prompt, orchestrator)

    return ProjectResponse(
        success=True,
        project_id=project_id,
        message="Build started"
    )

def run_build(project_id: str, prompt: str, orchestrator: MERNStackOrchestrator):
    """Run build in background thread"""
    try:
        def progress_callback(log):
            progress_queue.put({
                "type": "progress",
                "project_id": project_id,
                "data": log
            })

        print(f"🔨 [BUILD] Starting: {project_id}")
        result = orchestrator.build_project(prompt, progress_callback)

        active_builds[project_id]["status"] = "completed"
        active_builds[project_id]["result"] = result

        progress_queue.put({
            "type": "complete",
            "project_id": project_id,
            "data": result
        })

        print(f"✅ [BUILD] Completed: {project_id}")

    except Exception as e:
        print(f"❌ [BUILD] Failed: {project_id}")
        traceback.print_exc()
        
        active_builds[project_id]["status"] = "failed"
        active_builds[project_id]["error"] = str(e)

        progress_queue.put({
            "type": "error",
            "project_id": project_id,
            "error": str(e)
        })

@app.get("/api/build/{project_id}")
async def get_build(project_id: str):
    if project_id not in active_builds:
        return JSONResponse(status_code=404, content={"error": "Build not found"})
    
    build = active_builds[project_id]
    return {
        "project_id": project_id,
        "status": build["status"],
        "prompt": build["prompt"],
        "result": build.get("result"),
        "error": build.get("error")
    }

@app.delete("/api/build/{project_id}")
async def stop_build(project_id: str):
    if project_id not in active_builds:
        return JSONResponse(status_code=404, content={"error": "Build not found"})

    orch = active_builds[project_id].get("orchestrator")
    if orch:
        try:
            orch.cleanup()
        except Exception as e:
            print(f"⚠️ Cleanup error: {e}")

    del active_builds[project_id]
    return {"message": "Build stopped"}

# ------------------------------------------------------------------
# WEBSOCKET - With better error handling
# ------------------------------------------------------------------

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    client_host = websocket.client.host if websocket.client else "unknown"
    origin = websocket.headers.get("origin", "no-origin")
    
    print(f"🔌 [WS] Connection attempt from {client_host}, origin: {origin}")
    
    try:
        await manager.connect(websocket)
        
        # Send welcome message
        await websocket.send_json({
            "type": "connected",
            "message": "WebSocket connected successfully"
        })
        
        # Keep connection alive
        while True:
            try:
                data = await websocket.receive_text()
                if data == "ping":
                    await websocket.send_json({"type": "pong"})
            except WebSocketDisconnect:
                print(f"🔌 [WS] Client {client_host} disconnected normally")
                break
            except Exception as e:
                print(f"⚠️ [WS] Receive error: {e}")
                break
                
    except Exception as e:
        print(f"❌ [WS] Connection error from {client_host}: {e}")
        traceback.print_exc()
    finally:
        await manager.disconnect(websocket)

# ------------------------------------------------------------------
# MAIN
# ------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=False,  # Disable reload for stable WebSocket
        log_level="info",
        ws_ping_interval=20,
        ws_ping_timeout=20,
    )