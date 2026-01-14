export interface Place {
  id: string
  name: string
  name_en: string
  region: string
  category: string
  description: string
  latitude: number
  longitude: number
  rating: number
  review_count: number
  image_url?: string
  tags: string[]
  trending_score: number
}

export interface Review {
  id: string
  place_id: string
  source: 'reddit' | 'youtube' | 'blog'
  content: string
  sentiment_score: number
  created_at: string
  author: string
  url: string
}

export interface Route {
  id: string
  places: Place[]
  total_distance: number
  total_duration: number
  optimized_order: number[]
}

export interface TransportOption {
  type: 'ktx' | 'bus' | 'subway' | 'taxi'
  departure: string
  arrival: string
  duration: number
  price: number
  departure_time?: string
}

export interface SentimentAnalysis {
  place_id: string
  overall_score: number
  positive_keywords: string[]
  negative_keywords: string[]
  review_count: number
  trend: 'rising' | 'stable' | 'declining'
}
