#include <algorithm>
#include <iostream>
#include <utility>
using namespace std;

pair<int, int> booking[100005];  // (종료 시각, 시작 시각)

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> booking[i].second >> booking[i].first;
    sort(booking, booking + n);  // 일찍 끝나는 신청부터
    int count = 0;
    int last = 0;  // 마지막으로 승인한 신청의 종료 시각
    for (int i = 0; i < n; i++) {
        if (booking[i].second >= last) {
            count++;
            last = booking[i].first;
        }
    }
    cout << count << "\n";
    return 0;
}
