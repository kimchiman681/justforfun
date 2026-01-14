"""
경로 최적화기
TSP 알고리즘 기반 여행 동선 최적화
"""

from typing import List, Tuple, Dict, Any
import numpy as np
from itertools import permutations


class RouteOptimizer:
    """TSP 알고리즘 기반 경로 최적화"""

    def __init__(self):
        pass

    def calculate_distance(
        self, lat1: float, lon1: float, lat2: float, lon2: float
    ) -> float:
        """
        두 좌표 간 거리 계산 (Haversine formula)

        Args:
            lat1, lon1: 출발지 좌표
            lat2, lon2: 도착지 좌표

        Returns:
            거리 (km)
        """
        R = 6371  # 지구 반경 (km)

        lat1_rad = np.radians(lat1)
        lat2_rad = np.radians(lat2)
        delta_lat = np.radians(lat2 - lat1)
        delta_lon = np.radians(lon2 - lon1)

        a = (
            np.sin(delta_lat / 2) ** 2
            + np.cos(lat1_rad) * np.cos(lat2_rad) * np.sin(delta_lon / 2) ** 2
        )
        c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))

        return R * c

    def build_distance_matrix(
        self, places: List[Dict[str, Any]]
    ) -> np.ndarray:
        """
        장소들 간 거리 행렬 생성

        Args:
            places: 장소 리스트 (latitude, longitude 포함)

        Returns:
            거리 행렬
        """
        n = len(places)
        matrix = np.zeros((n, n))

        for i in range(n):
            for j in range(n):
                if i != j:
                    matrix[i][j] = self.calculate_distance(
                        places[i]["latitude"],
                        places[i]["longitude"],
                        places[j]["latitude"],
                        places[j]["longitude"],
                    )

        return matrix

    def optimize_brute_force(
        self, distance_matrix: np.ndarray
    ) -> Tuple[List[int], float]:
        """
        완전 탐색 TSP (장소 수가 적을 때 사용)

        Args:
            distance_matrix: 거리 행렬

        Returns:
            (최적 방문 순서, 총 거리)
        """
        n = len(distance_matrix)
        if n > 10:
            raise ValueError("Too many places for brute force. Use optimize_greedy instead.")

        min_distance = float("inf")
        best_route = None

        for perm in permutations(range(n)):
            distance = sum(
                distance_matrix[perm[i]][perm[i + 1]] for i in range(n - 1)
            )
            if distance < min_distance:
                min_distance = distance
                best_route = list(perm)

        return best_route, min_distance

    def optimize_greedy(
        self, distance_matrix: np.ndarray, start: int = 0
    ) -> Tuple[List[int], float]:
        """
        탐욕적 TSP (Nearest Neighbor)

        Args:
            distance_matrix: 거리 행렬
            start: 시작 인덱스

        Returns:
            (방문 순서, 총 거리)
        """
        n = len(distance_matrix)
        visited = [False] * n
        route = [start]
        visited[start] = True
        total_distance = 0

        current = start
        for _ in range(n - 1):
            nearest = None
            nearest_distance = float("inf")

            for j in range(n):
                if not visited[j] and distance_matrix[current][j] < nearest_distance:
                    nearest = j
                    nearest_distance = distance_matrix[current][j]

            if nearest is not None:
                route.append(nearest)
                visited[nearest] = True
                total_distance += nearest_distance
                current = nearest

        return route, total_distance

    def optimize(
        self, places: List[Dict[str, Any]], method: str = "auto"
    ) -> Dict[str, Any]:
        """
        최적 경로 계산

        Args:
            places: 장소 리스트
            method: 알고리즘 선택 (auto, brute_force, greedy)

        Returns:
            최적화 결과
        """
        if len(places) < 2:
            return {
                "route": list(range(len(places))),
                "total_distance": 0,
                "method": "none",
            }

        distance_matrix = self.build_distance_matrix(places)

        # 방법 자동 선택
        if method == "auto":
            method = "brute_force" if len(places) <= 10 else "greedy"

        if method == "brute_force":
            route, total_distance = self.optimize_brute_force(distance_matrix)
        else:
            route, total_distance = self.optimize_greedy(distance_matrix)

        return {
            "route": route,
            "total_distance": total_distance,
            "method": method,
            "distance_matrix": distance_matrix.tolist(),
        }


if __name__ == "__main__":
    # 테스트
    optimizer = RouteOptimizer()

    places = [
        {"name": "경복궁", "latitude": 37.5796, "longitude": 126.9770},
        {"name": "남산타워", "latitude": 37.5512, "longitude": 126.9882},
        {"name": "홍대", "latitude": 37.5563, "longitude": 126.9236},
        {"name": "강남역", "latitude": 37.4979, "longitude": 127.0276},
    ]

    result = optimizer.optimize(places)
    print(f"최적 경로: {result['route']}")
    print(f"총 거리: {result['total_distance']:.2f} km")
