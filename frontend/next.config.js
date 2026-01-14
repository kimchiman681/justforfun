/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    domains: ['kakaocdn.net', 'img.youtube.com'],
  },
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: 'http://localhost:8000/api/:path*',
      },
    ]
  },
}

module.exports = nextConfig
