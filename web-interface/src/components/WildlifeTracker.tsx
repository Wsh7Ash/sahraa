import { PawPrint } from 'lucide-react'

interface Props {
  day: number
}

export default function WildlifeTracker({ day }: Props) {
  const species = [
    { name: 'Arabian Oryx', population: 120, trend: '+5%' },
    { name: 'Sand Gazelle', population: 280, trend: '-2%' },
    { name: 'Desert Fox', population: 45, trend: '+3%' },
    { name: 'Houbara Bustard', population: 85, trend: '0%' },
  ]

  return (
    <div className="bg-white rounded-xl shadow-lg p-6">
      <div className="flex items-center space-x-2 mb-4">
        <PawPrint className="w-5 h-5 text-green-600" />
        <h2 className="text-lg font-semibold">Wildlife Tracker</h2>
      </div>
      
      <div className="space-y-3">
        {species.map((s, index) => (
          <div key={index} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
            <div>
              <p className="font-semibold">{s.name}</p>
              <p className="text-sm text-gray-600">{s.population} individuals</p>
            </div>
            <div className={`text-sm font-semibold ${s.trend.startsWith('+') ? 'text-green-600' : s.trend.startsWith('-') ? 'text-red-600' : 'text-gray-600'}`}>
              {s.trend}
            </div>
          </div>
        ))}
      </div>
      
      <div className="mt-4 p-3 bg-green-50 rounded-lg border border-green-200">
        <p className="text-sm text-green-800">
          <strong>Conservation Status:</strong> Oryx population recovering
        </p>
      </div>
    </div>
  )
}
