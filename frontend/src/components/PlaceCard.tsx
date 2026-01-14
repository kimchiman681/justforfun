'use client'

import { Place } from '@/lib/types'

interface PlaceCardProps {
  place: Place
  onClick?: () => void
}

export default function PlaceCard({ place, onClick }: PlaceCardProps) {
  return (
    <div
      onClick={onClick}
      className="bg-white rounded-xl shadow-lg overflow-hidden hover:shadow-xl transition cursor-pointer"
    >
      <div className="relative h-48 bg-gray-300">
        {place.image_url && (
          <img
            src={place.image_url}
            alt={place.name}
            className="w-full h-full object-cover"
          />
        )}
        {place.trending_score > 80 && (
          <span className="absolute top-2 right-2 bg-red-500 text-white text-xs px-2 py-1 rounded-full">
            HOT
          </span>
        )}
      </div>
      <div className="p-4">
        <div className="flex justify-between items-start mb-2">
          <h3 className="text-lg font-semibold">{place.name}</h3>
          <span className="text-yellow-500">★ {place.rating.toFixed(1)}</span>
        </div>
        <p className="text-gray-500 text-sm mb-2">{place.region}</p>
        <p className="text-gray-600 text-sm line-clamp-2">{place.description}</p>
        <div className="flex flex-wrap gap-1 mt-3">
          {place.tags.slice(0, 3).map((tag) => (
            <span
              key={tag}
              className="bg-gray-100 text-gray-600 text-xs px-2 py-1 rounded"
            >
              #{tag}
            </span>
          ))}
        </div>
      </div>
    </div>
  )
}
