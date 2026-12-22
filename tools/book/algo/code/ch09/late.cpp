#include <algorithm>
#include <functional>
#include <iostream>
#include <utility>
using namespace std;

pair<int, int> job[1000];       // (점수, 마감)
bool used[1001];                // used[t]: t번 시간이 찼는가

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++)
        cin >> job[i].second >> job[i].first;
    //[pick
    sort(job, job + n, greater<pair<int, int>>());  // 점수 큰 순
    int total = 0;
    for (int i = 0; i < n; i++) {
        for (int t = job[i].second; t >= 1; t--) {  // 늦은 칸부터
            if (used[t]) continue;
            used[t] = true;
            total += job[i].first;
            break;
        }
    }
    //]
    cout << total << "\n";
}
