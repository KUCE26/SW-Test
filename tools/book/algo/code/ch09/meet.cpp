#include <algorithm>
#include <iostream>
#include <utility>
using namespace std;

pair<int, int> meet[1000];      // (끝, 시작) 순서로 담는다

int main() {
    //[pick
    int n, clean;               // clean: 회의 사이 청소 시간
    cin >> n >> clean;
    for (int i = 0; i < n; i++)
        cin >> meet[i].second >> meet[i].first;
    sort(meet, meet + n);       // 끝나는 시각이 빠른 순
    int count = 0;
    int ready = 0;              // 다음 회의를 시작할 수 있는 시각
    for (int i = 0; i < n; i++) {
        if (meet[i].second < ready) continue;   // 아직 못 쓴다
        count++;
        ready = meet[i].first + clean;
    }
    cout << count << "\n";
    //]
}
