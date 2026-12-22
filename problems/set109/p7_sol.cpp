#include <algorithm>
#include <iostream>
#include <utility>
using namespace std;

pair<int, int> light[100005];

int main() {
    int n, length;
    cin >> n >> length;
    for (int i = 0; i < n; i++) cin >> light[i].first >> light[i].second;
    sort(light, light + n);
    int covered = 0;  // 0부터 여기까지 비춤
    int count = 0;
    int i = 0;
    while (covered < length) {
        int far = covered;
        // 빈틈없이 이어지는 조명 중 가장 멀리 비추는 것
        while (i < n && light[i].first <= covered) {
            far = max(far, light[i].second);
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
