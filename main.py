lass TSPSolver:
    def __init__(self, cost_matrix):
        self.matrix = cost_matrix
        self.num_cities = len(cost_matrix)

    def _get_route_cost(self, route):
        """Tính tổng chi phí của một vòng lộ trình cụ thể"""
        cost = 0
        for i in range(len(route) - 1):
            u, v = route[i], route[i+1]
            if self.matrix[u][v] == -1:
                return float('inf')
            cost += self.matrix[u][v]
        return cost

    def greedy_nearest_neighbor(self, start_city):
        """Thuật toán Greedy tiêu chuẩn từ một điểm xuất phát cụ thể (0-based)"""
        visited = [False] * self.num_cities
        route = [start_city]
        visited[start_city] = True
        current = start_city

        for _ in range(self.num_cities - 1):
            next_city = -1
            min_dist = float('inf')
            
            for neighbor in range(self.num_cities):
                if not visited[neighbor] and self.matrix[current][neighbor] != -1:
                    if self.matrix[current][neighbor] < min_dist:
                        min_dist = self.matrix[current][neighbor]
                        next_city = neighbor
            
            if next_city == -1:  # Bị kẹt đường, không đi tiếp được
                return None
            
            route.append(next_city)
            visited[next_city] = True
            current = next_city

        # Quay lại thành phố ban đầu
        route.append(start_city)
        return route

    def optimize_2opt(self, route):
        """NÂNG CẤP 1: Thuật toán 2-Opt để gỡ các đường bắt chéo, tối ưu lộ trình"""
        best_route = route[:]
        best_cost = self._get_route_cost(best_route)
        improved = True

        while improved:
            improved = False
            # Duyệt qua các cặp cạnh trong lộ trình để thử đảo ngược
            for i in range(1, len(best_route) - 2):
                for j in range(i + 1, len(best_route) - 1):
                    # Tạo lộ trình mới bằng cách đảo ngược đoạn giữa i và j
                    new_route = best_route[:]
                    new_route[i:j+1] = reversed(best_route[i:j+1])
                    new_cost = self._get_route_cost(new_route)

                    # Nếu lộ trình mới tốt hơn, cập nhật ngay
                    if new_cost < best_cost:
                        best_route = new_route
                        best_cost = new_cost
                        improved = True
        return best_route, best_cost

    def solve(self):
        """NÂNG CẤP 2: Multi-start - Chạy Greedy trên toàn bộ các thành phố và tối ưu"""
        best_global_cost = float('inf')
        best_global_route = []
        starting_city_used = -1

        print("--- TIẾN TRÌNH KHẢO SÁT ĐA ĐIỂM KHỞI ĐẦU ---")
        for start in range(self.num_cities):
            # 1. Chạy Greedy từ thành phố 'start'
            initial_route = self.greedy_nearest_neighbor(start)
            if not initial_route:
                continue
            initial_cost = self._get_route_cost(initial_route)
            
            # 2. Đưa qua bộ lọc 2-Opt để tối ưu thêm
            optimized_route, optimized_cost = self.optimize_2opt(initial_route)
            
            # Hiển thị kết quả của từng điểm xuất phát cho thầy xem
            display_route = [c + 1 for c in optimized_route] # Đổi sang 1-based index
            print(f"Xuất phát từ Thành phố {start + 1}: Chi phí Greedy = {initial_cost} -> Chi phí sau 2-Opt = {optimized_cost}")

            # 3. Lưu lại kết quả tốt nhất hệ thống
            if optimized_cost < best_global_cost:
                best_global_cost = optimized_cost
                best_global_route = optimized_route
                starting_city_used = start

        print("\n--- KẾT LUẬN CUỐI CÙNG CHO BÁO CÁO ---")
        final_route = [c + 1 for c in best_global_route]
        print(f"🌟 Điểm xuất phát tối ưu nhất: Thành phố {starting_city_used + 1}")
        print(f"🗺️ Lộ trình hoàn hảo nhất: {' -> '.join(map(str, final_route))}")
        print(f"💰 Tổng chi phí nhỏ nhất tìm được: {best_global_cost}")


# Driver Code để chạy thử
if __name__ == "__main__":
    # Ma trận khoảng cách đầu vào
    tsp_matrix = [
        [-1, 10, 15, 20], 
        [10, -1, 35, 25], 
        [15, 35, -1, 30], 
        [20, 25, 30, -1]
    ]

    # Khởi tạo đối tượng giải bài toán
    solver = TSPSolver(tsp_matrix)
    solver.solve()
