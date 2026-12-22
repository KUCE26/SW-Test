#include <iostream>
#include <vector>
using namespace std;

int goal;
vector<int> edge[11], path;
bool on[11];                   // 지금 걷는 길 위에 있는가

//[dfs
void walk(int v) {
    on[v] = true;
    path.push_back(v);
    if (v == goal) {
        for (int x : path) cout << x << " ";
        cout << "\n";
    } else {
        for (int next : edge[v])
            if (!on[next]) walk(next);
    }
    on[v] = false;             // 되돌리기
    path.pop_back();
}
//]

int main() {
    int n, m;
    cin >> n >> m >> goal;
    while (m--) {
        int a, b;
        cin >> a >> b;
        edge[a].push_back(b);
        edge[b].push_back(a);
    }
    walk(1);
}
