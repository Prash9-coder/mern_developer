import React, { useState, useEffect, useRef } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import toast, { Toaster } from 'react-hot-toast'
import { Cpu } from 'lucide-react'

import ProjectForm from './components/ProjectForm'
import BuildProgress from './components/BuildProgress'
import ProjectResult from './components/ProjectResult'

function App() {
    const [currentStep, setCurrentStep] = useState('input')
    const [projectId, setProjectId] = useState(null)
    const [buildLogs, setBuildLogs] = useState([])
    const [projectResult, setProjectResult] = useState(null)
    const [connected, setConnected] = useState(false)

    const wsRef = useRef(null)
    const heartbeatRef = useRef(null)
    const reconnectTimeoutRef = useRef(null)
    const reconnectAttemptsRef = useRef(0)

    // ------------------------------------------------------------------
    // WEBSOCKET CONNECTION - FIXED FOR FASTAPI
    // ------------------------------------------------------------------
    useEffect(() => {
        connectWebSocket()

        return () => {
            if (heartbeatRef.current) {
                clearInterval(heartbeatRef.current)
            }
            if (reconnectTimeoutRef.current) {
                clearTimeout(reconnectTimeoutRef.current)
            }
            if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
                wsRef.current.close()
            }
        }
    }, [])

    const connectWebSocket = () => {
        // Clean up existing connection
        if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
            wsRef.current.close()
        }

        console.log('🔄 Attempting WebSocket connection...')
        
        try {
            const wsProtocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
            const socket = new WebSocket(`${wsProtocol}//${window.location.host}/ws`)
            wsRef.current = socket

            socket.onopen = () => {
                console.log('✅ WebSocket Connected')
                setConnected(true)
                reconnectAttemptsRef.current = 0
                toast.success('Connected to AI Developer')

                // Start heartbeat
                if (heartbeatRef.current) {
                    clearInterval(heartbeatRef.current)
                }
                heartbeatRef.current = setInterval(() => {
                    if (socket.readyState === WebSocket.OPEN) {
                        socket.send('ping')
                    }
                }, 10000) // Every 10 seconds
            }

            socket.onmessage = (event) => {
                try {
                    const message = JSON.parse(event.data)
                    console.log('📥 Message:', message)

                    // Handle connection confirmation
                    if (message.type === 'connected') {
                        console.log('✅ Server confirmed connection')
                        return
                    }

                    // Handle pong
                    if (message.type === 'pong') {
                        console.log('💓 Heartbeat pong received')
                        return
                    }

                    // Filter messages by project ID
                    if (message.project_id && projectId && message.project_id !== projectId) {
                        return
                    }

                    if (message.type === 'progress') {
                        setBuildLogs(prev => [...prev, message.data])
                    }

                    if (message.type === 'complete') {
                        setProjectResult(message.data)
                        setCurrentStep('complete')
                        toast.success('🎉 Project built successfully!')
                    }

                    if (message.type === 'error') {
                        toast.error(`Build failed: ${message.error}`)
                        setCurrentStep('input')
                    }
                } catch (err) {
                    console.error('Failed to parse message:', err, event.data)
                }
            }

            socket.onerror = (error) => {
                console.error('❌ WebSocket error:', error)
            }

            socket.onclose = (event) => {
                console.log('🔌 WebSocket disconnected:', event.code, event.reason)
                setConnected(false)

                // Clear heartbeat
                if (heartbeatRef.current) {
                    clearInterval(heartbeatRef.current)
                }

                // Reconnect logic
                if (event.code !== 1000) { // 1000 = normal closure
                    reconnectAttemptsRef.current++
                    const delay = Math.min(1000 * Math.pow(2, reconnectAttemptsRef.current), 30000)
                    
                    console.log(`🔄 Reconnecting in ${delay/1000}s... (attempt ${reconnectAttemptsRef.current})`)
                    
                    if (reconnectTimeoutRef.current) {
                        clearTimeout(reconnectTimeoutRef.current)
                    }
                    
                    reconnectTimeoutRef.current = setTimeout(() => {
                        connectWebSocket()
                    }, delay)
                }
            }
        } catch (err) {
            console.error('Failed to create WebSocket:', err)
            setConnected(false)
            
            // Retry connection
            reconnectAttemptsRef.current++
            const delay = Math.min(1000 * Math.pow(2, reconnectAttemptsRef.current), 30000)
            
            reconnectTimeoutRef.current = setTimeout(() => {
                connectWebSocket()
            }, delay)
        }
    }

    // ------------------------------------------------------------------
    // START BUILD - UPDATED FOR FASTAPI
    // ------------------------------------------------------------------
    const handleStartBuild = async (prompt, options) => {
        if (!connected) {
            toast.error('Not connected to server. Retrying...')
            connectWebSocket()
            return
        }

        try {
            const res = await fetch('http://127.0.0.1:5000/api/build', {
                method: 'POST',
                headers: { 
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ 
                    prompt, 
                    language: 'en',
                    options: options || {}
                })
            })

            if (!res.ok) {
                throw new Error(`HTTP error! status: ${res.status}`)
            }

            const data = await res.json()

            if (data.success) {
                setProjectId(data.project_id)
                setBuildLogs([])
                setProjectResult(null)
                setCurrentStep('building')
                toast.success('Build started!')
            } else {
                toast.error(data.message || 'Failed to start build')
            }
        } catch (error) {
            console.error('Build error:', error)
            toast.error(`Failed to start build: ${error.message}`)
        }
    }

    // ------------------------------------------------------------------
    // STOP BUILD
    // ------------------------------------------------------------------
    const handleStopBuild = async () => {
        if (!projectId) return

        try {
            const res = await fetch(`http://127.0.0.1:5000/api/build/${projectId}`, {
                method: 'DELETE'
            })

            if (res.ok) {
                toast.success('Build stopped')
            }
        } catch (error) {
            console.error('Stop error:', error)
            toast.error('Failed to stop build')
        }

        setCurrentStep('input')
        setProjectId(null)
        setBuildLogs([])
    }

    // ------------------------------------------------------------------
    // NEW PROJECT
    // ------------------------------------------------------------------
    const handleNewProject = () => {
        setCurrentStep('input')
        setProjectId(null)
        setBuildLogs([])
        setProjectResult(null)
    }

    // ------------------------------------------------------------------
    // UI
    // ------------------------------------------------------------------
    return (
        <div className="min-h-screen bg-gradient-to-br from-gray-900 via-blue-900 to-gray-900">
            <Toaster position="top-right" />

            <header className="border-b border-white/10 bg-white/5 backdrop-blur-sm">
                <div className="container mx-auto px-4 py-6 flex items-center justify-between">
                    <div className="flex items-center space-x-3">
                        <div className="p-2 bg-blue-600 rounded-lg">
                            <Cpu className="w-8 h-8 text-white" />
                        </div>
                        <div>
                            <h1 className="text-2xl font-bold text-white">
                                MERN Stack AI Developer
                            </h1>
                            <p className="text-sm text-gray-400">
                                Build full-stack apps with AI
                            </p>
                        </div>
                    </div>

                    <div className="flex items-center space-x-2">
                        <div className={`w-3 h-3 rounded-full animate-pulse ${
                            connected ? 'bg-green-500' : 'bg-red-500'
                        }`} />
                        <span className="text-sm text-gray-400">
                            {connected ? 'Connected' : 'Disconnected'}
                        </span>
                    </div>
                </div>
            </header>

            <main className="container mx-auto px-4 py-8">
                <AnimatePresence mode="wait">
                    {currentStep === 'input' && (
                        <ProjectForm 
                            key="form"
                            onSubmit={handleStartBuild} 
                            disabled={!connected}
                        />
                    )}

                    {currentStep === 'building' && (
                        <BuildProgress 
                            key="progress"
                            logs={buildLogs} 
                            onStop={handleStopBuild} 
                        />
                    )}

                    {currentStep === 'complete' && projectResult && (
                        <ProjectResult
                            key="result"
                            result={projectResult}
                            onNewProject={handleNewProject}
                        />
                    )}
                </AnimatePresence>
            </main>
        </div>
    )
}

export default App