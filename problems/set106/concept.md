## 언제 쓰나요
- "가장 적은 횟수", "최단 거리", "몇 분 뒤에 도착"을 물을 때 (한 번 움직이는 비용이 모두 1)
- 불이나 물처럼 매 분 한 칸씩 "번지는" 상황
- 수를 연산으로 바꾸는 문제처럼 "상태"에서 "다음 상태"로 가는 최소 횟수

## 기본 코드 틀
```cpp
int dist[100][100];                 // -1이면 아직 안 간 칸
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++) dist[i][j] = -1;
queue<pair<int, int>> q;
dist[sr][sc] = 0;
q.push({sr, sc});
while (!q.empty()) {
    int r = q.front().first;
    int c = q.front().second;
    q.pop();
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (grid[nr][nc] == 1 || dist[nr][nc] != -1) continue;
        dist[nr][nc] = dist[r][c] + 1;   // 넣을 때 표시
        q.push({nr, nc});
    }
}
```

## 자주 하는 실수
- 꺼낼 때 방문 표시를 해서 같은 칸이 여러 번 큐에 들어가기
- 시작점의 거리를 0으로 두지 않거나 큐에 넣지 않기
- 시작점이 여러 개인데 하나씩 따로 BFS 하기 (처음에 모두 넣어요)
- 열쇠·남은 횟수처럼 상태가 더 있는데 방문 배열은 칸 좌표로만 만들기
