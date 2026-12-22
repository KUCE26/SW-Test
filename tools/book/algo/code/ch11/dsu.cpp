#include <iostream>
using namespace std;

//[find
int parent[100001], member[100001];

int findRoot(int x) {
    if (parent[x] == x) return x;                // 대표
    return parent[x] = findRoot(parent[x]);      // 경로 압축
}
//]

//[unite
bool unite(int a, int b) {
    a = findRoot(a);             // 두 대표를 먼저 찾는다
    b = findRoot(b);
    if (a == b) return false;    // 이미 같은 무리
    if (member[a] < member[b]) { int t = a; a = b; b = t; }
    parent[b] = a;               // 작은 무리를 큰 무리 밑에
    member[a] += member[b];
    return true;
}
//]

int main() {
    //[main
    int n, m;
    cin >> n >> m;
    for (int v = 1; v <= n; v++) { parent[v] = v; member[v] = 1; }
    int groups = n;              // 처음에는 모두 혼자
    while (m--) {
        int a, b;
        cin >> a >> b;
        if (unite(a, b)) groups--;    // 합쳐졌을 때만
        cout << groups << " ";
    }
    cout << "\n";
    //]
}
