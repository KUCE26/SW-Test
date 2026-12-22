#include <cstdlib>
#include <iostream>
#include <utility>
using namespace std;

int main() {
    pair<int, int> a, b;
    cin >> a.first >> a.second;
    cin >> b.first >> b.second;

    auto [r1, c1] = a;  // 두 값을 두 변수로
    auto [r2, c2] = b;
    cout << abs(r1 - r2) + abs(c1 - c2) << "\n";

    pair<int, int> p = min(a, b);  // first 먼저, 다음 second
    cout << p.first << " " << p.second << "\n";
    return 0;
}
