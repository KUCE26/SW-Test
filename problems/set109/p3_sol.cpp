#include <algorithm>
#include <iostream>
#include <utility>
using namespace std;

pair<int, int> show[100005];  // (끝나는 시각, 시작 시각)

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> show[i].second >> show[i].first;
    sort(show, show + n);  // 일찍 끝나는 공연부터
    int count = 0;
    int last = 0;  // 마지막으로 고른 공연이 끝난 시각
    for (int i = 0; i < n; i++) {
        if (show[i].second >= last) {
            count++;
            last = show[i].first;
        }
    }
    cout << count << "\n";
    return 0;
}
