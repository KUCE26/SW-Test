#include <algorithm>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

vector<int> after[1001];
int indeg[1001], need[1001], finish_at[1001];

int main() {
    int n, m;
    cin >> n >> m;
    for (int v = 1; v <= n; v++) cin >> need[v];
    while (m--) {
        int a, b;
        cin >> a >> b;
        after[a].push_back(b);
        indeg[b]++;                  // b 앞에 남은 일이 하나 늘었다
    }
    //[loop
    queue<int> q;
    for (int v = 1; v <= n; v++)
        if (indeg[v] == 0) q.push(v);
    int done = 0, last = 0;
    while (!q.empty()) {
        int now = q.front();
        q.pop();
        done++;
        finish_at[now] += need[now];      // 시작 시각 + 걸리는 시간
        last = max(last, finish_at[now]);
        for (int next : after[now]) {
            // next 의 시작은 앞 일이 가장 늦게 끝나는 때
            finish_at[next] = max(finish_at[next], finish_at[now]);
            if (--indeg[next] == 0) q.push(next);
        }
    }
    if (done < n) cout << -1 << "\n";     // 고리가 있다
    else cout << last << "\n";
    //]
}
