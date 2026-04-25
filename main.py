from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends
from fastapi.middleware.cors import CORSMiddleware
import json
import base64
import time
from core.ml_processor import MLProcessor
from models.database import engine, Base, get_db
from models import schema
from api.routes import router

# Create DB tables only if they don't already exist
Base.metadata.create_all(bind=engine, checkfirst=True)

app = FastAPI(title="Emotion & Engagement Detection API")
app.include_router(router, prefix="/api")
ml_processor = MLProcessor()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Emotion Detection API"}

@app.websocket("/ws/stream/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str, db=Depends(get_db)):
    await websocket.accept()
    frame_count = 0
    start_time = time.time()
    try:
        while True:
            # Receive base64 encoded frame
            data = await websocket.receive_text()
            frame_count += 1
            
            # Process frame
            try:
                result = ml_processor.process_frame(data)
                
                # Save to DB every 10 frames to avoid DB lock
                if frame_count % 10 == 0:
                    try:
                        top_emotion = "neutral"
                        if result["faces"]:
                            # Find the most common emotion
                            emotions = [f["top_emotion"] for f in result["faces"]]
                            top_emotion = max(set(emotions), key=emotions.count)
                            
                        log = schema.SessionLog(
                            session_id=session_id,
                            total_faces=result["total_faces"],
                            engagement_score=result["engagement_score"],
                            top_emotion=top_emotion
                        )
                        # We need a new session per log write in async context or use the injected db.
                        # Since we are in an async loop with a sync DB session from Depends, 
                        # it's better to instantiate it here to avoid thread issues with sqlite.
                        from models.database import SessionLocal
                        with SessionLocal() as session:
                            session.add(log)
                            session.commit()
                    except Exception as db_err:
                        print(f"DB Error: {db_err}")

                await websocket.send_json(result)
            except Exception as e:
                print(f"Error processing frame: {e}")
                await websocket.send_json({"error": str(e)})
                
    except WebSocketDisconnect:
        print(f"Client {session_id} disconnected")
