#include <algorithm>
#include <iostream>
#include <utility>
using namespace std;

pair<int, int> cloth[100005];

int main() {
    int n, length;
    cin >> n >> length;
    for (int i = 0; i < n; i++) cin >> cloth[i].first >> cloth[i].second;
    sort(cloth, cloth + n);
    int covered = 0;  // 0부터 여기까지 덮음
    int count = 0;
    int i = 0;
    while (covered < length) {
        int far = covered;
        // 빈틈없이 이어지는 천 중 가장 멀리 가는 것
        while (i < n && cloth[i].first <= covered) {
            far = max(far, cloth[i].second);
            i++;
        }
        if (far == covered) {
            cout << -1 << "\n";
            return 0;
        }
        covered = far;
        count++;
    }
    cout << count << "\n";
    return 0;
}
