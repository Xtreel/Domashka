
def numIslands_dfs(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    # grid: Двумерный список (m x n) из '0' и '1'
    m, n = len(grid), len(grid[0])
    count = 0

    def dfs(i: int, j: int) -> None:
        # Проверка выхода за границы карты и типа клетки
        if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] == "0":
            return
        grid[i][j] = "0"   # помечаем как посещённое
        dfs(i + 1, j)
        dfs(i - 1, j)
        dfs(i, j + 1)
        dfs(i, j - 1)

    for i in range(m):
        for j in range(n):
            # Если находим сушу - это новый остров
            if grid[i][j] == "1":
                count += 1
                dfs(i, j)
    return count

if __name__ == "__main__":
    grid = [["1"]]
    print(f"Количество островов: {numIslands_dfs(grid)}\n")