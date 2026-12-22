#include <algorithm>
#include <iostream>
#include <utility>
using namespace std;

pair<int, int> job[1005];  // (점수, 마감)
int room[1005];            // 시간마다 더 할 수 있는 심부름 수

int main() {
    int n, d, k, b;
    cin >> n >> d >> k >> b;
    for (int t = 1; t <= d; t++) room[t] = k;
    for (int i = 0; i < max(b, 1); i++) {
        int t;
        cin >> t;
        if (t > 0) room[t] = 0;  // 차 마시는 시간
    }
    for (int i = 0; i < n; i++) cin >> job[i].second >> job[i].first;
    sort(job, job + n);
    long long total = 0;
    for (int i = n - 1; i >= 0; i--) {  // 점수가 큰 것부터
        // 마감 안에서 가장 늦은 빈 시간에 넣기
        for (int t = job[i].second; t >= 1; t--) {
            if (room[t] > 0) {
                room[t]--;
                total += job[i].first;
                break;
            }
        }
    }
    cout << total << "\n";
    return 0;
}
