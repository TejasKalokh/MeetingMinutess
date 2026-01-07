import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    
    print(f"\n{'='*50}")
    print(f"🚀 Starting SmartMeet API Server")
    print(f"{'='*50}")
    print(f"📡 Server: http://{host}:{port}")
    print(f"📚 Docs: http://{host}:{port}/docs")
    print(f"{'='*50}\n")
    
    uvicorn.run("main:app", host=host, port=port, reload=False)
