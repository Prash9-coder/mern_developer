import React from 'react'
import { motion } from 'framer-motion'
import {
    CheckCircle,
    ExternalLink,
    Download,
    Code,
    Play,
    Volume2,
    FileText,
    Github,
    Sparkles
} from 'lucide-react'

const ProjectResult = ({ result, onNewProject }) => {
    if (!result) return null

    const {
        project_name,
        build_time,
        urls = {},
        analysis = {},
        review,
        explanation
    } = result

    const {
        description = '',
        features = [],
        tech_stack = { frontend: [], backend: [], database: '' }
    } = analysis

    const handleDownload = (url) => {
        if (!url) return
        window.open(url, '_blank', 'noopener,noreferrer')
    }

    const handleGithubPush = () => {
        alert('GitHub automation will be enabled in the next update 🚀')
    }

    return (
        <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            className="max-w-6xl mx-auto"
        >
            {/* Success Header */}
            <div className="text-center mb-8">
                <motion.div
                    initial={{ scale: 0 }}
                    animate={{ scale: 1 }}
                    transition={{ type: 'spring', stiffness: 200 }}
                    className="inline-block mb-4"
                >
                    <CheckCircle className="w-20 h-20 text-green-500" />
                </motion.div>

                <h2 className="text-4xl font-bold text-white mb-2">
                    🎉 Project Built Successfully!
                </h2>
                <p className="text-gray-400 text-lg">
                    Your MERN stack application is ready to use
                </p>
                {build_time && (
                    <p className="text-sm text-gray-500 mt-2">
                        Built in {build_time}
                    </p>
                )}
            </div>

            {/* Project Info */}
            <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 p-6 mb-6">
                <h3 className="text-xl font-bold text-white mb-4">
                    {project_name}
                </h3>

                <p className="text-gray-400 mb-4">
                    {description}
                </p>

                <div className="flex flex-wrap gap-2">
                    {features.map((feature, index) => (
                        <span
                            key={index}
                            className="px-3 py-1 bg-blue-500/20 border border-blue-500/30 rounded-full text-sm text-blue-400"
                        >
                            {feature}
                        </span>
                    ))}
                </div>
            </div>

            {/* Quick Actions */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
                {/* Live URLs */}
                <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 p-6">
                    <h4 className="text-white font-bold mb-4 flex items-center space-x-2">
                        <Play className="w-5 h-5 text-green-400" />
                        <span>Live Application</span>
                    </h4>

                    <div className="space-y-3">
                        {urls.frontend && (
                            <a
                                href={urls.frontend}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="flex items-center justify-between p-3 bg-white/5 hover:bg-white/10 rounded-lg border border-white/10 hover:border-blue-500/50 transition group"
                            >
                                <div>
                                    <p className="text-white font-medium group-hover:text-blue-400">
                                        Frontend
                                    </p>
                                    <p className="text-sm text-gray-400">
                                        {urls.frontend}
                                    </p>
                                </div>
                                <ExternalLink className="w-5 h-5 text-gray-400 group-hover:text-blue-400" />
                            </a>
                        )}

                        {urls.backend && (
                            <a
                                href={urls.backend}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="flex items-center justify-between p-3 bg-white/5 hover:bg-white/10 rounded-lg border border-white/10 hover:border-green-500/50 transition group"
                            >
                                <div>
                                    <p className="text-white font-medium group-hover:text-green-400">
                                        Backend API
                                    </p>
                                    <p className="text-sm text-gray-400">
                                        {urls.backend}
                                    </p>
                                </div>
                                <ExternalLink className="w-5 h-5 text-gray-400 group-hover:text-green-400" />
                            </a>
                        )}
                    </div>
                </div>

                {/* Downloads */}
                <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 p-6">
                    <h4 className="text-white font-bold mb-4 flex items-center space-x-2">
                        <Download className="w-5 h-5 text-purple-400" />
                        <span>Downloads</span>
                    </h4>

                    <div className="space-y-3">
                        {urls.source_zip && (
                            <button
                                onClick={() => handleDownload(urls.source_zip)}
                                className="w-full flex items-center justify-between p-3 bg-white/5 hover:bg-white/10 rounded-lg border border-white/10 hover:border-purple-500/50 transition group"
                            >
                                <div className="flex items-center space-x-3">
                                    <Code className="w-5 h-5 text-purple-400" />
                                    <span className="text-white group-hover:text-purple-400">
                                        Source Code
                                    </span>
                                </div>
                                <Download className="w-4 h-4 text-gray-400 group-hover:text-purple-400" />
                            </button>
                        )}

                        {urls.documentation && (
                            <button
                                onClick={() => handleDownload(urls.documentation)}
                                className="w-full flex items-center justify-between p-3 bg-white/5 hover:bg-white/10 rounded-lg border border-white/10 hover:border-purple-500/50 transition group"
                            >
                                <div className="flex items-center space-x-3">
                                    <FileText className="w-5 h-5 text-purple-400" />
                                    <span className="text-white group-hover:text-purple-400">
                                        Documentation
                                    </span>
                                </div>
                                <Download className="w-4 h-4 text-gray-400 group-hover:text-purple-400" />
                            </button>
                        )}

                        {explanation?.audio_file && (
                            <button
                                onClick={() =>
                                    handleDownload(explanation.audio_file)
                                }
                                className="w-full flex items-center justify-between p-3 bg-white/5 hover:bg-white/10 rounded-lg border border-white/10 hover:border-purple-500/50 transition group"
                            >
                                <div className="flex items-center space-x-3">
                                    <Volume2 className="w-5 h-5 text-purple-400" />
                                    <span className="text-white group-hover:text-purple-400">
                                        Voice Explanation
                                    </span>
                                </div>
                                <Download className="w-4 h-4 text-gray-400 group-hover:text-purple-400" />
                            </button>
                        )}
                    </div>
                </div>
            </div>

            {/* Code Quality */}
            {review && (
                <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 p-6 mb-6">
                    <h4 className="text-white font-bold mb-4">
                        Code Quality Report
                    </h4>

                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                        <div className="text-center p-4 bg-white/5 rounded-lg">
                            <p className="text-3xl font-bold text-white mb-1">
                                {review.overall_score}
                            </p>
                            <p className="text-sm text-gray-400">
                                Overall Score
                            </p>
                        </div>

                        <div className="text-center p-4 bg-white/5 rounded-lg">
                            <p className="text-3xl font-bold text-green-400 mb-1">
                                {review.files_reviewed}
                            </p>
                            <p className="text-sm text-gray-400">
                                Files Reviewed
                            </p>
                        </div>

                        <div className="text-center p-4 bg-white/5 rounded-lg">
                            <p className="text-3xl font-bold text-yellow-400 mb-1">
                                {review.summary?.total_security_issues || 0}
                            </p>
                            <p className="text-sm text-gray-400">
                                Security Issues
                            </p>
                        </div>

                        <div className="text-center p-4 bg-white/5 rounded-lg">
                            <p className="text-3xl font-bold text-blue-400 mb-1">
                                {review.summary?.total_performance_issues || 0}
                            </p>
                            <p className="text-sm text-gray-400">
                                Performance Tips
                            </p>
                        </div>
                    </div>
                </div>
            )}

            {/* Tech Stack */}
            <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 p-6 mb-6">
                <h4 className="text-white font-bold mb-4">
                    Technology Stack
                </h4>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div>
                        <p className="text-sm text-gray-400 mb-2">Frontend</p>
                        <div className="flex flex-wrap gap-2">
                            {tech_stack.frontend.map((tech, index) => (
                                <span
                                    key={index}
                                    className="px-2 py-1 bg-blue-500/20 border border-blue-500/30 rounded text-xs text-blue-400"
                                >
                                    {tech}
                                </span>
                            ))}
                        </div>
                    </div>

                    <div>
                        <p className="text-sm text-gray-400 mb-2">Backend</p>
                        <div className="flex flex-wrap gap-2">
                            {tech_stack.backend.map((tech, index) => (
                                <span
                                    key={index}
                                    className="px-2 py-1 bg-green-500/20 border border-green-500/30 rounded text-xs text-green-400"
                                >
                                    {tech}
                                </span>
                            ))}
                        </div>
                    </div>

                    <div>
                        <p className="text-sm text-gray-400 mb-2">Database</p>
                        <span className="px-2 py-1 bg-yellow-500/20 border border-yellow-500/30 rounded text-xs text-yellow-400">
                            {tech_stack.database}
                        </span>
                    </div>
                </div>
            </div>

            {/* Actions */}
            <div className="flex flex-col md:flex-row gap-4">
                <motion.button
                    onClick={onNewProject}
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    className="flex-1 py-4 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 text-white font-bold rounded-xl shadow-lg shadow-blue-500/50 transition flex items-center justify-center space-x-2"
                >
                    <Sparkles className="w-5 h-5" />
                    <span>Build Another Project</span>
                </motion.button>

                <motion.button
                    onClick={handleGithubPush}
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    className="py-4 px-6 bg-white/10 hover:bg-white/20 border border-white/20 text-white font-bold rounded-xl transition flex items-center justify-center space-x-2"
                >
                    <Github className="w-5 h-5" />
                    <span>Push to GitHub</span>
                </motion.button>
            </div>
        </motion.div>
    )
}

export default ProjectResult
