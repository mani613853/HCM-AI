#!/usr/bin/env python
"""Simple script to run the FastAPI app"""

import sys
import os

# Add backend directory to path so app module can be imported
sys.path.insert(0, os.path.dirname(__file__))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)
