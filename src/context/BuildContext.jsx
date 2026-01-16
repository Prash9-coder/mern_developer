import { createContext, useContext, useState } from 'react'

const BuildContext = createContext(null)

export const BuildProvider = ({ children }) => {
    const [projectId, setProjectId] = useState(null)
    const [logs, setLogs] = useState([])
    const [result, setResult] = useState(null)

    const reset = () => {
        setProjectId(null)
        setLogs([])
        setResult(null)
    }

    return (
        <BuildContext.Provider
            value={{
                projectId,
                setProjectId,
                logs,
                setLogs,
                result,
                setResult,
                reset
            }}
        >
            {children}
        </BuildContext.Provider>
    )
}

export const useBuild = () => {
    const ctx = useContext(BuildContext)
    if (!ctx) throw new Error('useBuild must be used inside BuildProvider')
    return ctx
}
