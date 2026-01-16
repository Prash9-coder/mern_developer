# MERN Stack AI Developer

## Overview
An AI-powered MERN stack project generator that creates full-stack applications based on user descriptions.

## Project Architecture
- **Frontend**: React + Vite + TailwindCSS (port 5000)
- **Backend**: Python FastAPI (port 8000)
- **WebSocket**: Real-time build progress updates

## Key Files
- `main.py` - FastAPI backend server
- `orchestrator.py` - Core AI orchestration logic
- `src/App.jsx` - Main React frontend component
- `vite.config.js` - Vite configuration (port 5000, proxy to backend)
- `config/settings.py` - Backend configuration settings

## Development
- Frontend runs on port 5000 with Vite dev server
- Backend API runs on port 8000
- WebSocket connections proxied through Vite to backend

## Recent Changes
- January 2026: Configured for Replit environment
  - Updated Vite to use port 5000 with allowedHosts: true
  - Created config/settings.py for backend configuration
  - Updated PostCSS for TailwindCSS v4
  - Backend configured for port 8000
