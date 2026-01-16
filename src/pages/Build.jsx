import BuildProgress from '../components/BuildProgress'

const Build = ({ logs, onStop }) => {
    return <BuildProgress logs={logs} onStop={onStop} />
}

export default Build
