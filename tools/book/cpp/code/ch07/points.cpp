#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;

int main() {
//[read
    int n;
    cin >> n;
    vector<pair<int, int>> v;       // (행, 열) 목록
    for (int i = 0; i < n; i++) {
        int r, c;
        cin >> r >> c;
        v.push_back({r, c});
    }
//]
//[use
    int sum = 0;
    for (const auto& [r, c] : v) {   // 하나씩 풀어 받기
        sum += abs(r) + abs(c);
    }
    cout << sum << "\n";
//]
    return 0;
}
