export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-b from-white to-gray-100">
      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20">
        <div className="text-center">
          <h1 className="text-5xl font-bold text-gray-900 mb-6">
            Korea Travel Curator
          </h1>
          <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
            Reddit 커뮤니티의 생생한 리뷰와 AI 분석을 기반으로
            <br />
            당신만의 완벽한 한국 여행을 계획하세요
          </p>
          <div className="flex gap-4 justify-center">
            <button className="bg-korea-red text-white px-8 py-3 rounded-lg font-semibold hover:bg-red-700 transition">
              여행 시작하기
            </button>
            <button className="border-2 border-korea-blue text-korea-blue px-8 py-3 rounded-lg font-semibold hover:bg-korea-blue hover:text-white transition">
              인기 여행지 보기
            </button>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="container mx-auto px-4 py-16">
        <h2 className="text-3xl font-bold text-center mb-12">주요 기능</h2>
        <div className="grid md:grid-cols-3 gap-8">
          <FeatureCard
            title="AI 리뷰 분석"
            description="Reddit의 실제 여행 리뷰를 AI가 분석하여 진짜 인기있는 장소를 추천합니다."
            icon="🤖"
          />
          <FeatureCard
            title="최적 동선 생성"
            description="TSP 알고리즘으로 이동 시간을 최소화하는 최적의 여행 코스를 제안합니다."
            icon="🗺️"
          />
          <FeatureCard
            title="실시간 교통 정보"
            description="KTX, 고속버스, 지하철 등 다양한 교통수단 정보를 한눈에 확인하세요."
            icon="🚄"
          />
        </div>
      </section>

      {/* Trending Section */}
      <section className="bg-gray-50 py-16">
        <div className="container mx-auto px-4">
          <h2 className="text-3xl font-bold text-center mb-12">
            지금 뜨는 여행지
          </h2>
          <div className="grid md:grid-cols-4 gap-6">
            {['서울', '부산', '제주', '경주'].map((city) => (
              <div
                key={city}
                className="bg-white rounded-xl shadow-lg overflow-hidden hover:shadow-xl transition cursor-pointer"
              >
                <div className="h-48 bg-gray-300" />
                <div className="p-4">
                  <h3 className="text-xl font-semibold">{city}</h3>
                  <p className="text-gray-500 text-sm">인기 상승 중</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-8">
        <div className="container mx-auto px-4 text-center">
          <p>&copy; 2024 Korea Travel Curator. All rights reserved.</p>
        </div>
      </footer>
    </main>
  )
}

function FeatureCard({
  title,
  description,
  icon,
}: {
  title: string
  description: string
  icon: string
}) {
  return (
    <div className="bg-white p-6 rounded-xl shadow-lg hover:shadow-xl transition">
      <div className="text-4xl mb-4">{icon}</div>
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  )
}
