#include <iostream>
#include <vector>
using namespace std;

//[store
vector<int> edge[101];         // edge[v]: v의 이웃 목록
bool visited[101];

void dfs(int v) {
    visited[v] = true;         // 들어오자마자 표시
    cout << v << " ";
    for (int next : edge[v])
        if (!visited[next]) dfs(next);
}
//]

int main() {
    int n, m;
    cin >> n >> m;
    //[read
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        edge[a].push_back(b);      // 양방향이면 두 번 넣는다
        edge[b].push_back(a);
    }
    //]
    //[count
    int groups = 0;
    for (int v = 1; v <= n; v++) {
        if (visited[v]) continue;  // 이미 어느 무리에 속했다
        groups++;
        dfs(v);                    // 무리 하나를 모두 표시
        cout << "\n";
    }
    cout << groups << "\n";
    //]
}
