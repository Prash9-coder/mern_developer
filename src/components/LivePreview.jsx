import React, { useRef, useState } from 'react'
import { ExternalLink, RefreshCw } from 'lucide-react'

const LivePreview = ({ url }) => {
    const iframeRef = useRef(null)
    const [loading, setLoading] = useState(false)

    const handleRefresh = () => {
        if (!iframeRef.current || !url) return

        setLoading(true)
        iframeRef.current.src = url

        setTimeout(() => {
            setLoading(false)
        }, 800)
    }

    return (
        <div className="bg-white/5 backdrop-blur-lg rounded-2xl border border-white/10 overflow-hidden">
            {/* Header */}
            <div className="bg-white/5 px-4 py-3 border-b border-white/10 flex items-center justify-between">
                <div className="flex items-center space-x-3">
                    <div className="flex space-x-2">
                        <div className="w-3 h-3 rounded-full bg-red-500" />
                        <div className="w-3 h-3 rounded-full bg-yellow-500" />
                        <div className="w-3 h-3 rounded-full bg-green-500" />
                    </div>
                    <span className="text-white text-sm font-medium">
                        Live Preview
                    </span>
                </div>

                <div className="flex items-center space-x-2">
                    <button
                        onClick={handleRefresh}
                        disabled={!url}
                        className="p-2 hover:bg-white/10 rounded transition disabled:opacity-40"
                        title="Reload Preview"
                    >
                        <RefreshCw
                            className={`w-4 h-4 text-gray-400 ${loading ? 'animate-spin' : ''
                                }`}
                        />
                    </button>

                    {url && (
                        <a
                            href={url}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="p-2 hover:bg-white/10 rounded transition"
                            title="Open in new tab"
                        >
                            <ExternalLink className="w-4 h-4 text-gray-400" />
                        </a>
                    )}
                </div>
            </div>

            {/* Preview Area */}
            <div className="relative bg-white">
                {!url ? (
                    <div className="h-96 flex items-center justify-center text-gray-500 text-sm">
                        Live preview will appear here once the server starts.
                    </div>
                ) : (
                    <>
                        {loading && (
                            <div className="absolute inset-0 z-10 bg-white/70 flex items-center justify-center">
                                <span className="text-sm text-gray-600">
                                    Reloading preview...
                                </span>
                            </div>
                        )}

                        <iframe
                            ref={iframeRef}
                            src={url}
                            title="Live Preview"
                            className="w-full h-96 border-none"
                            sandbox="allow-scripts allow-same-origin allow-forms"
                            onLoad={() => setLoading(false)}
                        />
                    </>
                )}
            </div>
        </div>
    )
}

export default LivePreview
