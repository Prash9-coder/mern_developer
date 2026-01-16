# MERN Stack AI Developer - Windows Setup Script
Write-Host "🚀 MERN Stack AI Developer Setup Starting..." -ForegroundColor Cyan

# Check Node.js
Write-Host "`n📦 Checking Node.js..." -ForegroundColor Yellow
if (!(Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Node.js not found. Please install from https://nodejs.org" -ForegroundColor Red
    exit 1
}
Write-Host "✅ Node.js found: $(node --version)" -ForegroundColor Green

# Create project structure
Write-Host "`n📁 Creating project structure..." -ForegroundColor Yellow
$folders = @(
    "backend/src/config",
    "backend/src/services",
    "backend/src/controllers",
    "backend/src/routes",
    "frontend/src/components",
    "frontend/public"
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Force -Path $folder | Out-Null
}
Write-Host "✅ Project structure created" -ForegroundColor Green

# Backend setup
Write-Host "`n📦 Setting up Backend..." -ForegroundColor Yellow
Set-Location backend

$backendPackage = @{
    name = "mern-ai-developer-backend"
    version = "1.0.0"
    type = "module"
    scripts = @{
        start = "node src/server.js"
        dev = "nodemon src/server.js"
    }
    dependencies = @{
        express = "^4.18.2"
        cors = "^2.8.5"
        dotenv = "^16.3.1"
        "@huggingface/inference" = "^2.6.4"
        axios = "^1.6.2"
        "socket.io" = "^4.6.0"
        "node-fetch" = "^3.3.2"
    }
    devDependencies = @{
        nodemon = "^3.0.2"
    }
}

$backendPackage | ConvertTo-Json -Depth 10 | Set-Content package.json
npm install
Set-Location ..

# Frontend setup
Write-Host "`n📦 Setting up Frontend..." -ForegroundColor Yellow
Set-Location frontend

npm create vite@latest . -- --template react
npm install
npm install -D tailwindcss postcss autoprefixer
npm install axios socket.io-client lucide-react
npx tailwindcss init -p

Set-Location ..

Write-Host "`n✅ Setup Complete! Now configure your .env file" -ForegroundColor Green
Write-Host "📝 Copy .env.example to .env and add your Hugging Face token" -ForegroundColor Cyan