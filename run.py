"""
Saksham - ISKCON Devotee App
Run this file to start the production server.
Usage: python run.py
"""
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8080,
        reload=True,  # Set to False in production
        workers=1,    # Set to 4 in production (remove reload when using workers > 1)
    )
