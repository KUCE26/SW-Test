## 언제 쓰나요
- "이어져 있는가", "갈 수 있는가"를 물으면 (가장 적은 횟수는 묻지 않을 때)
- "덩어리의 개수", "가장 큰 넓이"처럼 붙어 있는 것을 묶어야 할 때
- "가능한 모든 경로"를 세거나 따져 봐야 할 때

## 기본 코드 틀
```cpp
int n, m;
int grid[100][100];
bool visited[100][100];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int dfs(int r, int c) {
    visited[r][c] = true;          // 들어오자마자 방문 표시
    int size = 1;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;  // 범위 먼저
        if (visited[nr][nc] || grid[nr][nc] == 0) continue;
        size += dfs(nr, nc);       // 이어서 탐색
    }
    return size;                   // 이 덩어리의 칸 수
}
```

## 자주 하는 실수
- 방문 표시를 빠뜨려 재귀가 끝나지 않기
- 격자 밖인지 확인하기 전에 배열을 읽기
- 테스트를 여러 번 돌리거나 다시 탐색할 때 방문 배열을 비우지 않기
- 모든 경로를 세면서 돌아올 때 방문 표시를 되돌리지 않기
