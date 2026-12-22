## 언제 쓰나요
- 「부모·자식」, 「조상」, 「아래에 딸린」처럼 위아래 관계가 나올 때
- N 곳을 N-1 개의 선이 모두 이어 줄 때 (트리)
- 「같은 그룹인지」, 「그룹이 몇 개인지」를 합치면서 계속 물을 때
- 모두를 가장 싼 비용으로 이어야 할 때 (최소 신장 트리)

## 기본 코드 틀
```cpp
int parent[100005]; // 처음에는 parent[i] = i

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]); // 경로 압축
}

bool unite(int a, int b) {
    a = findRoot(a);
    b = findRoot(b);
    if (a == b) return false; // 이미 같은 무리
    parent[a] = b;
    return true;
}
// 트리 돌기: 자식 목록을 만들고 재귀
vector<int> child[100005];
int subSize[100005];

void dfs(int node) {
    subSize[node] = 1;
    for (int next : child[node]) {
        dfs(next);
        subSize[node] += subSize[next];
    }
}
```

## 자주 하는 실수
- 대표를 찾지 않고 `parent[a] = b` 를 바로 해서 무리가 끊겨요
- 이미 같은 무리인데 합쳤다고 세어 무리 수가 틀려요
- 양방향 트리를 돌 때 부모로 되돌아가 끝없이 반복해요
- 자식 번호가 부모보다 항상 크다고 생각해요
