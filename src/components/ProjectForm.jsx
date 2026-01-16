import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { Sparkles, Code, Database, Shield, Zap } from 'lucide-react'

const templates = [
    {
        icon: '🛒',
        title: 'E-commerce Store',
        description: 'Full-featured online store with cart & payments',
        prompt:
            'Build an e-commerce website with product catalog, shopping cart, user authentication, and payment gateway integration'
    },
    {
        icon: '📹',
        title: 'Video Streaming',
        description: 'Netflix-like video streaming platform',
        prompt:
            'Create a video streaming platform like Netflix with user authentication, video upload, video player, watch history, and recommendations'
    },
    {
        icon: '💬',
        title: 'Chat Application',
        description: 'Real-time messaging app',
        prompt:
            'Build a real-time chat application with user authentication, private messaging, group chats, file sharing, and online status'
    },
    {
        icon: '📝',
        title: 'Blog Platform',
        description: 'Content management system',
        prompt:
            'Create a blog platform with user authentication, create/edit/delete posts, comments, categories, and rich text editor'
    },
    {
        icon: '📊',
        title: 'Dashboard',
        description: 'Analytics dashboard with charts',
        prompt:
            'Build an analytics dashboard with user authentication, data visualization, charts, reports, and export functionality'
    },
    {
        icon: '🎓',
        title: 'Learning Platform',
        description: 'Online course platform',
        prompt:
            'Create an online learning platform with courses, video lessons, quizzes, progress tracking, and certificates'
    }
]

const ProjectForm = ({ onSubmit }) => {
    const [prompt, setPrompt] = useState('')
    const [isSubmitting, setIsSubmitting] = useState(false)
    const [options, setOptions] = useState({
        typescript: false,
        authentication: true,
        darkMode: true,
        language: 'en'
    })

    const updateOption = (key, value) => {
        setOptions(prev => ({ ...prev, [key]: value }))
    }

    const handleSubmit = e => {
        e.preventDefault()
        if (!prompt.trim() || !onSubmit || isSubmitting) return

        setIsSubmitting(true)
        onSubmit(prompt.trim(), options)
    }

    const handleTemplateSelect = text => {
        setPrompt(text)
    }

    return (
        <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            className="max-w-5xl mx-auto"
        >
            {/* Header */}
            <div className="text-center mb-8">
                <motion.div
                    initial={{ scale: 0 }}
                    animate={{ scale: 1 }}
                    transition={{ type: 'spring', stiffness: 200 }}
                    className="inline-flex items-center space-x-2 px-4 py-2 bg-gradient-to-r from-blue-500/20 to-purple-500/20 rounded-full border border-blue-500/30 mb-4"
                >
                    <Sparkles className="w-5 h-5 text-yellow-400" />
                    <span className="text-white font-medium">
                        AI-Powered Development
                    </span>
                </motion.div>

                <h2 className="text-4xl font-bold text-white mb-3">
                    Describe Your Dream Project
                </h2>
                <p className="text-gray-400 text-lg">
                    Tell the AI what you want to build, and it will create a
                    complete MERN stack application for you
                </p>
            </div>

            <form onSubmit={handleSubmit} className="space-y-6">
                {/* Project Description */}
                <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 p-6">
                    <label
                        htmlFor="projectPrompt"
                        className="block text-white font-medium mb-3"
                    >
                        Project Description
                    </label>

                    <textarea
                        id="projectPrompt"
                        value={prompt}
                        onChange={e => setPrompt(e.target.value)}
                        placeholder="Example: Build an e-commerce website with product catalog, shopping cart, user authentication, payment gateway, and admin dashboard..."
                        className="w-full h-32 px-4 py-3 bg-white/5 border border-white/10 rounded-lg text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
                        required
                    />

                    <p className="mt-2 text-sm text-gray-400">
                        💡 Be specific about features you want. The AI will
                        analyze and build accordingly.
                    </p>
                </div>

                {/* Advanced Options */}
                <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 p-6">
                    <h3 className="text-white font-medium mb-4">
                        Advanced Options
                    </h3>

                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <label className="flex items-center space-x-3 cursor-pointer group">
                            <input
                                type="checkbox"
                                checked={options.authentication}
                                onChange={e =>
                                    updateOption(
                                        'authentication',
                                        e.target.checked
                                    )
                                }
                                className="w-5 h-5 rounded bg-white/5 border-white/10 text-blue-500 focus:ring-blue-500"
                            />
                            <Shield className="w-5 h-5 text-blue-400 group-hover:text-blue-300" />
                            <span className="text-white group-hover:text-blue-300 transition">
                                User Authentication (JWT)
                            </span>
                        </label>

                        <label className="flex items-center space-x-3 cursor-pointer group">
                            <input
                                type="checkbox"
                                checked={options.darkMode}
                                onChange={e =>
                                    updateOption(
                                        'darkMode',
                                        e.target.checked
                                    )
                                }
                                className="w-5 h-5 rounded bg-white/5 border-white/10 text-blue-500 focus:ring-blue-500"
                            />
                            <Zap className="w-5 h-5 text-purple-400 group-hover:text-purple-300" />
                            <span className="text-white group-hover:text-purple-300 transition">
                                Dark Mode Support
                            </span>
                        </label>

                        <label className="flex items-center space-x-3 cursor-pointer group">
                            <input
                                type="checkbox"
                                checked={options.typescript}
                                onChange={e =>
                                    updateOption(
                                        'typescript',
                                        e.target.checked
                                    )
                                }
                                className="w-5 h-5 rounded bg-white/5 border-white/10 text-blue-500 focus:ring-blue-500"
                            />
                            <Code className="w-5 h-5 text-green-400 group-hover:text-green-300" />
                            <span className="text-white group-hover:text-green-300 transition">
                                TypeScript
                            </span>
                        </label>

                        <div className="flex items-center space-x-3">
                            <Database className="w-5 h-5 text-yellow-400" />
                            <select
                                value={options.language}
                                onChange={e =>
                                    updateOption(
                                        'language',
                                        e.target.value
                                    )
                                }
                                className="flex-1 px-3 py-2 bg-white/5 border border-white/10 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                            >
                                <option value="en">English</option>
                                <option value="te">Telugu</option>
                                <option value="hi">Hindi</option>
                            </select>
                        </div>
                    </div>
                </div>

                {/* Templates */}
                <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 p-6">
                    <h3 className="text-white font-medium mb-4">
                        Quick Start Templates
                    </h3>

                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                        {templates.map((template, index) => (
                            <motion.button
                                key={index}
                                type="button"
                                onClick={() =>
                                    handleTemplateSelect(template.prompt)
                                }
                                whileHover={{ scale: 1.02 }}
                                whileTap={{ scale: 0.98 }}
                                className="text-left p-4 bg-white/5 hover:bg-white/10 border border-white/10 hover:border-blue-500/50 rounded-lg transition group"
                            >
                                <div className="text-3xl mb-2">
                                    {template.icon}
                                </div>
                                <h4 className="text-white font-medium mb-1 group-hover:text-blue-400 transition">
                                    {template.title}
                                </h4>
                                <p className="text-sm text-gray-400">
                                    {template.description}
                                </p>
                            </motion.button>
                        ))}
                    </div>
                </div>

                {/* Submit */}
                <motion.button
                    type="submit"
                    disabled={isSubmitting}
                    whileHover={{ scale: isSubmitting ? 1 : 1.02 }}
                    whileTap={{ scale: isSubmitting ? 1 : 0.98 }}
                    className="w-full py-4 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 disabled:opacity-60 text-white font-bold rounded-xl shadow-lg shadow-blue-500/40 transition flex items-center justify-center space-x-2"
                >
                    <Sparkles className="w-5 h-5" />
                    <span>
                        {isSubmitting
                            ? 'Building Project...'
                            : 'Build My Project with AI'}
                    </span>
                </motion.button>
            </form>
        </motion.div>
    )
}

export default ProjectForm
