# debug_ws.py - Minimal WebSocket Test Server
from fastapi import FastAPI, WebSocket
import uvicorn

app = FastAPI()

@app.get("/")
def root():
    return {"status": "HTTP working!"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    print(f"\n🔌 WebSocket connection attempt!")
    print(f"   Client: {websocket.client}")
    print(f"   Headers: {dict(websocket.headers)}\n")
    
    await websocket.accept()
    print("✅ WebSocket ACCEPTED!")
    
    await websocket.send_json({"type": "connected", "message": "Hello!"})
    
    try:
        while True:
            data = await websocket.receive_text()
            print(f"📥 Received: {data}")
            await websocket.send_json({"type": "echo", "data": data})
    except Exception as e:
        print(f"❌ WebSocket closed: {e}")

if __name__ == "__main__":
    print("\n" + "="*50)
    print("🚀 Debug WebSocket Server Starting...")
    print("="*50)
    print("HTTP:      http://127.0.0.1:5000")
    print("WebSocket: ws://127.0.0.1:5000/ws")
    print("="*50 + "\n")
    
    uvicorn.run(
        app, 
        host="127.0.0.1", 
        port=5000,  # 👈 Changed to 5000
        log_level="debug"
    )