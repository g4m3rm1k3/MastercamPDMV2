"""
MastercamPDM Backend API

This module is the entry point for the FastAPI application.
It defines the API endpoints that the React frontend will
call.

Author: Michael McLean
Created: 2026-01-01
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ===================================================================
# Application Setup
# ===================================================================



app = FastAPI(
    title="MastecamPDM API",
    description="Product Data Management for manufacturing files",
    version="0.1.0",
)

# ===================================================================
# CORS Configuration
# ===================================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===================================================================
# API Routes
# ===================================================================


@app.get("/api/health")
async def health_check():
    """
    Health check endpoint.
    """
    return {
        "status": "healthy",
        "version": "0.1.0"
    }