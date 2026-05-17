import { Cloud } from 'lucide-react'

interface Props {
  day: number
}

export default function ClimateChart({ day }: Props) {
  return (
    <div className="bg-white rounded-xl shadow-lg p-6">
      <div className="flex items-center space-x-2 mb-4">
        <Cloud className="w-5 h-5 text-blue-600" />
        <h2 className="text-lg font-semibold">Climate Data</h2>
      </div>
      
      <div className="space-y-4">
        <div>
          <div className="flex justify-between mb-2">
            <span className="text-sm text-gray-600">Temperature</span>
            <span className="font-semibold">38°C</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div className="bg-red-500 h-2 rounded-full" style={{ width: '76%' }} />
          </div>
        </div>
        
        <div>
          <div className="flex justify-between mb-2">
            <span className="text-sm text-gray-600">Humidity</span>
            <span className="font-semibold">12%</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div className="bg-blue-500 h-2 rounded-full" style={{ width: '12%' }} />
          </div>
        </div>
        
        <div>
          <div className="flex justify-between mb-2">
            <span className="text-sm text-gray-600">Wind Speed</span>
            <span className="font-semibold">18 km/h</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div className="bg-gray-500 h-2 rounded-full" style={{ width: '36%' }} />
          </div>
        </div>
      </div>
      
      <div className="mt-4 p-3 bg-yellow-50 rounded-lg border border-yellow-200">
        <p className="text-sm text-yellow-800">
          <strong>Alert:</strong> High temperature expected in coming days
        </p>
      </div>
    </div>
  )
}
