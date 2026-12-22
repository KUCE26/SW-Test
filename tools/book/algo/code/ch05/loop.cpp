#include <iostream>
#include <vector>
using namespace std;

vector<int> edge[101];
bool visited[101];

//[dfs
bool hasLoop(int v, int parent) {  // parent: 방금 온 곳
    visited[v] = true;
    for (int next : edge[v]) {
        if (next == parent) continue;      // 온 길은 뺀다
        if (visited[next]) return true;    // 다른 길로 또 만남
        if (hasLoop(next, v)) return true;
    }
    return false;
}
//]

int main() {
    int n, m;
    cin >> n >> m;
    while (m--) {
        int a, b;
        cin >> a >> b;
        edge[a].push_back(b);
        edge[b].push_back(a);
    }
    // 1번이 속한 무리만 검사한다
    cout << (hasLoop(1, 0) ? "YES" : "NO") << "\n";
}
