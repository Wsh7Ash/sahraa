import { Mountain } from 'lucide-react'

interface Props {
  day: number
}

export default function TerrainView({ day }: Props) {
  return (
    <div className="bg-white rounded-xl shadow-lg p-6">
      <div className="flex items-center space-x-2 mb-4">
        <Mountain className="w-5 h-5 text-amber-600" />
        <h2 className="text-lg font-semibold">Terrain View</h2>
      </div>
      
      <div className="aspect-video bg-gradient-to-b from-amber-200 to-amber-400 rounded-lg relative overflow-hidden">
        {/* Simulated dune visualization */}
        <div className="absolute bottom-0 left-0 right-0 h-1/2 bg-amber-600 rounded-t-full transform scale-x-150" />
        <div className="absolute bottom-0 left-1/4 right-1/4 h-1/3 bg-amber-700 rounded-t-full transform scale-x-125" />
        
        {/* Oasis */}
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-20 h-20 bg-blue-400 rounded-full opacity-70" />
        
        {/* Day indicator */}
        <div className="absolute top-4 right-4 bg-white bg-opacity-80 px-3 py-1 rounded-full text-sm font-semibold">
          Day {day}
        </div>
      </div>
      
      <div className="mt-4 grid grid-cols-3 gap-4 text-sm">
        <div className="text-center">
          <p className="text-gray-600">Dune Height</p>
          <p className="font-bold text-lg">15m</p>
        </div>
        <div className="text-center">
          <p className="text-gray-600">Oasis Water</p>
          <p className="font-bold text-lg">75%</p>
        </div>
        <div className="text-center">
          <p className="text-gray-600">Vegetation</p>
          <p className="font-bold text-lg">45%</p>
        </div>
      </div>
    </div>
  )
}
