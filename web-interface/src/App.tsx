import { useState } from 'react'
import TerrainView from './components/TerrainView'
import ClimateChart from './components/ClimateChart'
import WildlifeTracker from './components/WildlifeTracker'
import { Mountain, Cloud, PawPrint } from 'lucide-react'

function App() {
  const [simulationDay, setSimulationDay] = useState(0)
  const [isRunning, setIsRunning] = useState(false)

  return (
    <div className="min-h-screen bg-gradient-to-br from-amber-50 to-yellow-100">
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center space-x-3">
            <div className="w-10 h-10 bg-amber-600 rounded-lg flex items-center justify-center">
              <Mountain className="w-6 h-6 text-white" />
            </div>
            <div>
              <h1 className="text-2xl font-bold text-gray-900">Sahraa</h1>
              <p className="text-sm text-gray-600">Desert Ecosystem Simulator</p>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <div className="space-y-6">
            <TerrainView day={simulationDay} />
            <ClimateChart day={simulationDay} />
          </div>

          <div>
            <WildlifeTracker day={simulationDay} />
          </div>
        </div>
      </main>
    </div>
  )
}

export default App
