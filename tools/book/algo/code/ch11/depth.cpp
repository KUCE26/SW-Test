#include <iostream>
using namespace std;

int parent[1001];

int main() {
    int n;
    cin >> n;
    for (int v = 2; v <= n; v++) cin >> parent[v];  // 1번이 뿌리
    //[up
    int deepest = 0;
    for (int v = 1; v <= n; v++) {
        int depth = 0;
        for (int x = v; x != 1; x = parent[x]) depth++; // 위로
        if (depth > deepest) deepest = depth;
    }
    //]
    cout << deepest << "\n";
}
