import { useEffect, useRef } from 'react'

export const useWebSocket = (url, onMessage) => {
    const socketRef = useRef(null)

    useEffect(() => {
        try {
            socketRef.current = new WebSocket(url)

            socketRef.current.onmessage = (event) => {
                onMessage(JSON.parse(event.data))
            }

            socketRef.current.onerror = () => {
                console.error('WebSocket error')
            }
        } catch (e) {
            console.warn('WebSocket unavailable')
        }

        return () => socketRef.current?.close()
    }, [url])

    return socketRef
}
