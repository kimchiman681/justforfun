import axios from 'axios'

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
  timeout: 10000,
})

// Places API
export const placesApi = {
  getAll: () => api.get('/api/places'),
  getById: (id: string) => api.get(`/api/places/${id}`),
  getByRegion: (region: string) => api.get(`/api/places/region/${region}`),
  getTrending: () => api.get('/api/places/trending'),
}

// Reviews API
export const reviewsApi = {
  getByPlace: (placeId: string) => api.get(`/api/reviews/place/${placeId}`),
  getSentimentAnalysis: (placeId: string) =>
    api.get(`/api/reviews/sentiment/${placeId}`),
}

// Route API
export const routeApi = {
  optimize: (placeIds: string[]) =>
    api.post('/api/routes/optimize', { place_ids: placeIds }),
  getTransportOptions: (from: string, to: string) =>
    api.get(`/api/routes/transport?from=${from}&to=${to}`),
}

export default api
