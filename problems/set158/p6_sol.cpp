#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<string> name(n);
    for (string& s : name) cin >> s;
    vector<vector<int>> like(n, vector<int>(n));
    for (auto& row : like)
        for (int& x : row) cin >> x;

    // 번호를 이름의 사전 순서로 늘어놓고 출발해요
    vector<int> order(n);
    for (int i = 0; i < n; i++) order[i] = i;
    auto byName = [&name](int a, int b) { return name[a] < name[b]; };
    sort(order.begin(), order.end(), byName);

    int best = -1000000;
    vector<int> bestOrder;
    do {
        int score = 0;
        for (int i = 0; i + 1 < n; i++) score += like[order[i]][order[i + 1]];
        if (score > best) {  // 클 때만 바꾸면 앞선 배치가 남아요
            best = score;
            bestOrder = order;
        }
    } while (next_permutation(order.begin(), order.end(), byName));

    cout << best << "\n";
    for (int i : bestOrder) cout << name[i] << " ";
    cout << "\n";
    return 0;
}
