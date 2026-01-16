import React, { useEffect, useRef } from 'react'
import { motion } from 'framer-motion'
import {
    Loader,
    Terminal,
    Square,
    Code,
    Database,
    Globe,
    Zap
} from 'lucide-react'

const BuildProgress = ({ logs = [], onStop }) => {
    const logsEndRef = useRef(null)

    useEffect(() => {
        logsEndRef.current?.scrollIntoView({ behavior: 'smooth' })
    }, [logs])

    const getPhaseIcon = (message = '') => {
        if (message.includes('Phase 1') || message.toLowerCase().includes('analyz')) return '🧠'
        if (message.includes('Phase 2') || message.toLowerCase().includes('structure')) return '📁'
        if (message.includes('Phase 3') || message.toLowerCase().includes('generat')) return '💻'
        if (message.includes('Phase 4') || message.toLowerCase().includes('depend')) return '📦'
        if (message.includes('Phase 5') || message.toLowerCase().includes('vs code')) return '🖥️'
        if (message.includes('Phase 6') || message.toLowerCase().includes('server')) return '🚀'
        if (message.includes('Phase 7') || message.toLowerCase().includes('review')) return '👁️'
        if (message.includes('Phase 8') || message.toLowerCase().includes('explain')) return '📚'
        if (message.includes('Phase 9') || message.toLowerCase().includes('verif')) return '✅'
        return '⚙️'
    }

    const getLogColor = (message = '') => {
        const msg = message.toLowerCase()
        if (msg.includes('✅') || msg.includes('success') || msg.includes('complete')) return 'text-green-400'
        if (msg.includes('❌') || msg.includes('error') || msg.includes('failed')) return 'text-red-400'
        if (msg.includes('⚠️') || msg.includes('warning')) return 'text-yellow-400'
        if (msg.includes('🔧') || msg.includes('fix')) return 'text-blue-400'
        return 'text-gray-300'
    }

    const currentPhase =
        logs.length > 0 ? logs[logs.length - 1].message : 'Initializing build...'

    const steps = [
        { icon: Code, label: 'Analysis', keywords: ['analyz'] },
        { icon: Database, label: 'Code Gen', keywords: ['generat', 'code'] },
        { icon: Globe, label: 'Install', keywords: ['depend', 'install'] },
        { icon: Zap, label: 'Deploy', keywords: ['server', 'start'] }
    ]

    return (
        <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            className="max-w-6xl mx-auto"
        >
            {/* Header */}
            <div className="text-center mb-8">
                <motion.div
                    animate={{ rotate: 360 }}
                    transition={{ duration: 2, repeat: Infinity, ease: 'linear' }}
                    className="inline-block mb-4"
                >
                    <Loader className="w-16 h-16 text-blue-500" />
                </motion.div>

                <h2 className="text-3xl font-bold text-white mb-2">
                    Building Your Project
                </h2>
                <p className="text-gray-400">
                    AI is analyzing, coding, and deploying your application...
                </p>
            </div>

            {/* Current Phase */}
            <div className="bg-gradient-to-r from-blue-500/20 to-purple-500/20 backdrop-blur-lg rounded-2xl border border-blue-500/30 p-6 mb-6">
                <div className="flex items-center justify-between gap-4">
                    <div className="flex items-center space-x-4 min-w-0">
                        <div className="text-4xl">{getPhaseIcon(currentPhase)}</div>
                        <div className="min-w-0">
                            <p className="text-sm text-gray-400">Current Task</p>
                            <p className="text-lg font-semibold text-white truncate max-w-[400px]">
                                {currentPhase}
                            </p>
                        </div>
                    </div>

                    {onStop && (
                        <motion.button
                            onClick={onStop}
                            whileHover={{ scale: 1.05 }}
                            whileTap={{ scale: 0.95 }}
                            className="px-4 py-2 bg-red-500/20 hover:bg-red-500/30 border border-red-500/50 text-red-400 rounded-lg flex items-center space-x-2 transition"
                        >
                            <Square className="w-4 h-4" />
                            <span>Stop Build</span>
                        </motion.button>
                    )}
                </div>
            </div>

            {/* Progress Steps */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
                {steps.map((step, index) => {
                    const isActive = logs.some(log =>
                        step.keywords.some(k => log.message.toLowerCase().includes(k))
                    )

                    const isComplete = logs.some(
                        log =>
                            isActive &&
                            (log.message.includes('✅') ||
                                log.message.toLowerCase().includes('complete'))
                    )

                    return (
                        <div
                            key={index}
                            className={`p-4 rounded-xl border transition ${isComplete
                                ? 'bg-green-500/20 border-green-500/50'
                                : isActive
                                    ? 'bg-blue-500/20 border-blue-500/50'
                                    : 'bg-white/5 border-white/10'
                                }`}
                        >
                            <step.icon
                                className={`w-8 h-8 mb-2 ${isComplete
                                    ? 'text-green-400'
                                    : isActive
                                        ? 'text-blue-400'
                                        : 'text-gray-500'
                                    }`}
                            />
                            <p
                                className={`font-medium ${isComplete
                                    ? 'text-green-400'
                                    : isActive
                                        ? 'text-blue-400'
                                        : 'text-gray-500'
                                    }`}
                            >
                                {step.label}
                            </p>
                        </div>
                    )
                })}
            </div>

            {/* Build Logs */}
            <div className="bg-black/50 backdrop-blur-lg rounded-2xl border border-white/10 overflow-hidden">
                <div className="bg-white/5 px-4 py-3 border-b border-white/10 flex items-center space-x-2">
                    <Terminal className="w-5 h-5 text-green-400" />
                    <span className="text-white font-medium">Build Console</span>
                    <div className="flex-1" />
                    <div className="flex space-x-2">
                        <div className="w-3 h-3 rounded-full bg-red-500" />
                        <div className="w-3 h-3 rounded-full bg-yellow-500" />
                        <div className="w-3 h-3 rounded-full bg-green-500" />
                    </div>
                </div>

                <div className="p-4 h-96 overflow-y-auto font-mono text-sm">
                    {logs.length === 0 ? (
                        <p className="text-gray-500">Waiting for build to start...</p>
                    ) : (
                        logs.map((log, index) => (
                            <motion.div
                                key={index}
                                initial={{ opacity: 0, x: -10 }}
                                animate={{ opacity: 1, x: 0 }}
                                transition={{ delay: Math.min(index * 0.02, 0.3) }}
                                className={`mb-2 ${getLogColor(log.message)}`}
                            >
                                <span className="text-gray-500 mr-2">
                                    [{new Date(log.timestamp).toLocaleTimeString()}]
                                </span>
                                {log.message}
                            </motion.div>
                        ))
                    )}
                    <div ref={logsEndRef} />
                </div>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-3 gap-4 mt-6">
                <div className="bg-white/5 rounded-xl border border-white/10 p-4 text-center">
                    <p className="text-2xl font-bold text-white">{logs.length}</p>
                    <p className="text-sm text-gray-400">Build Steps</p>
                </div>
                <div className="bg-white/5 rounded-xl border border-white/10 p-4 text-center">
                    <p className="text-2xl font-bold text-green-400">
                        {logs.filter(l => l.message.includes('✅')).length}
                    </p>
                    <p className="text-sm text-gray-400">Completed</p>
                </div>
                <div className="bg-white/5 rounded-xl border border-white/10 p-4 text-center">
                    <p className="text-2xl font-bold text-red-400">
                        {logs.filter(l => l.message.includes('❌')).length}
                    </p>
                    <p className="text-sm text-gray-400">Errors</p>
                </div>
            </div>
        </motion.div>
    )
}

export default BuildProgress
