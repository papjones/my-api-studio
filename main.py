from fastapi import FastAPI
from fastapi.responses import RedirectResponse

# Import routers from the modular apis package
from apis.profanity_filter import profanity_router

# Initialize FastAPI application with rich metadata
app = FastAPI(
    title="Modular API Studio",
    description="A single Python FastAPI application hosting multiple sub-APIs modularly.",
    version="1.0.0",
)

# ---------------------------------------------------------
# Register modular API Routers
# To add a new API, import its router and include it here:
# ---------------------------------------------------------

# 1. Profanity Filter API
app.include_router(
    profanity_router,
    prefix="/api/profanity",
    tags=["Profanity Filter"]
)


# Root endpoint redirects to interactive API documentation (/docs)
@app.get("/", include_in_schema=False)
async def root_redirect():
    return RedirectResponse(url="/docs")


# Health/Status endpoint for the overall system
@app.get("/status", tags=["System"])
async def system_status():
    return {
        "status": "healthy",
        "apis": [
            {"name": "Profanity Filter", "endpoint": "/api/profanity", "version": "1.0.0"}
        ]
    }
