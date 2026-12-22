#include <iostream>
using namespace std;

int parent[1001];                // 뿌리 1의 부모는 0

int main() {
    int n, a, b;
    cin >> n;
    for (int v = 2; v <= n; v++) cin >> parent[v];
    cin >> a >> b;
    //[mark
    bool seen[1001] = {false};
    for (int x = a; x != 0; x = parent[x])
        seen[x] = true;          // a 와 그 조상에 표시
    int y = b;
    while (!seen[y]) y = parent[y];  // 처음 만나는 표시
    //]
    cout << y << "\n";
}
