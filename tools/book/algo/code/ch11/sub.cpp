#include <iostream>
#include <vector>
using namespace std;

//[dfs
vector<int> child[10001];
int score[10001];
long long total[10001];          // 부분 트리의 점수 합

void dfs(int v) {
    total[v] = score[v];         // 자기 것부터
    for (int c : child[v]) {
        dfs(c);                  // 자식을 먼저 끝내고
        total[v] += total[c];    // 그 합을 더한다
    }
}
//]

int main() {
    int n;
    cin >> n;
    //[build
    for (int v = 2; v <= n; v++) {
        int p;
        cin >> p;
        child[p].push_back(v);   // p 의 자식 목록에 v
    }
    //]
    for (int v = 1; v <= n; v++) cin >> score[v];
    dfs(1);
    for (int v = 1; v <= n; v++) cout << total[v] << " ";
    cout << "\n";
}
