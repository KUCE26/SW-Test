#include <iostream>
#include <vector>
using namespace std;

vector<int> child[10001];
int subSize[10001];

void dfs(int node) {
    subSize[node] = 1; // 자기 자신
    for (int i = 0; i < (int)child[node].size(); i++) {
        int next = child[node][i];
        dfs(next);
        subSize[node] += subSize[next];
    }
}

int main() {
    int n, q;
    cin >> n >> q;
    for (int i = 2; i <= n; i++) {
        int p;
        cin >> p;
        child[p].push_back(i);
    }
    dfs(1);
    for (int i = 0; i < q; i++) {
        int x;
        cin >> x;
        cout << subSize[x] << "\n";
    }
    return 0;
}
