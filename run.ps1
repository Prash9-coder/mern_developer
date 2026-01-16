# MERN Stack AI Developer - Windows Run Script
Write-Host "🚀 Starting MERN Stack AI Developer..." -ForegroundColor Cyan

# Check if .env exists
if (!(Test-Path .env)) {
    Write-Host "❌ .env file not found. Please copy .env.example to .env and configure it." -ForegroundColor Red
    exit 1
}

# Start backend
Write-Host "`n🔧 Starting Backend Server..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd backend; npm run dev"

Start-Sleep -Seconds 3

# Start frontend
Write-Host "`n🎨 Starting Frontend Server..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd frontend; npm run dev"

Write-Host "`n✅ Application started successfully!" -ForegroundColor Green
Write-Host "📱 Frontend: http://127.0.0.1:3000" -ForegroundColor Cyan
Write-Host "🔧 Backend: http://127.0.0.1:5000" -ForegroundColor Cyan