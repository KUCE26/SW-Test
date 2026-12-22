#include <iostream>
#include <vector>
using namespace std;

int parent[100001];
long long member[100001];
long long joinedPairs = 0; // 서로 갈 수 있는 도시 쌍의 수

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

void unite(int a, int b) {
    a = findRoot(a);
    b = findRoot(b);
    if (a == b) return;
    joinedPairs += member[a] * member[b];
    parent[a] = b;
    member[b] += member[a];
}

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<int> from(m), to(m), order(k);
    vector<bool> closed(m, false);
    for (int i = 0; i < m; i++) cin >> from[i] >> to[i];
    for (int i = 0; i < k; i++) {
        cin >> order[i];
        order[i]--;
        closed[order[i]] = true;
    }
    for (int i = 1; i <= n; i++) {
        parent[i] = i;
        member[i] = 1;
    }
    for (int i = 0; i < m; i++) {
        if (!closed[i]) unite(from[i], to[i]); // 끝까지 남는 도로
    }
    long long all = (long long)n * (n - 1) / 2;
    vector<long long> answer(k);
    int cut = -1; // 1번과 N번이 처음 끊기는 폐쇄 차례
    for (int i = k - 1; i >= 0; i--) { // 거꾸로 다시 잇기
        answer[i] = all - joinedPairs;
        bool before = findRoot(1) == findRoot(n);
        unite(from[order[i]], to[order[i]]);
        if (!before && findRoot(1) == findRoot(n)) cut = i + 1;
    }
    if (findRoot(1) != findRoot(n)) cut = 0; // 처음부터 못 감
    for (int i = 0; i < k; i++) {
        if (i > 0) cout << " ";
        cout << answer[i];
    }
    cout << "\n" << cut << "\n";
    return 0;
}
