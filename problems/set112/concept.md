## 언제 쓰나요
- 「지금 남은 것 중 가장 작은(큰) 것」을 계속 꺼내야 할 때
- 「A 를 해야 B 를 할 수 있다」처럼 앞뒤 관계가 있을 때 (위상 정렬)
- 길마다 비용이 다를 때 가장 싼 길 (다익스트라, 비용은 0 이상)
- 정점이 100개 안팎이고 모든 쌍의 거리가 필요할 때 (플로이드)

## 기본 코드 틀
```cpp
// 다익스트라: (거리, 정점) 을 작은 거리부터 꺼냄
priority_queue<pair<long long, int>, vector<pair<long long, int>>,
               greater<pair<long long, int>>> pq;
vector<long long> dist(n + 1, -1); // -1 은 아직 모름
dist[start] = 0;
pq.push({0, start});
while (!pq.empty()) {
    long long d = pq.top().first;
    int now = pq.top().second;
    pq.pop();
    if (d > dist[now]) continue; // 옛 기록은 버림
    for (int i = 0; i < (int)edge[now].size(); i++) {
        int next = edge[now][i].first;
        long long nd = d + edge[now][i].second;
        if (dist[next] == -1 || nd < dist[next]) {
            dist[next] = nd;
            pq.push({nd, next});
        }
    }
}
```

## 자주 하는 실수
- `priority_queue<int>` 는 **큰 것부터** 나와요. 작은 것부터면 `greater` 를 써요
- 큐에 남은 옛 거리를 건너뛰지 않아서 느려져요
- 한 방향 길을 양방향으로 넣거나 그 반대로 해요
- 거리의 합이 `int` 를 넘어요
