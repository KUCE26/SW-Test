#include <algorithm>
#include <iostream>
using namespace std;

//[cmp
struct Job { long long t, w; };   // 걸리는 시간, 1분마다 붙는 벌점

bool cmp(const Job &a, const Job &b) {
    // a를 먼저 할 때의 추가 벌점이 더 작으면 a가 앞
    return a.t * b.w < b.t * a.w;
}
//]

Job job[1000];

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> job[i].t >> job[i].w;
    sort(job, job + n, cmp);
    //[sum
    long long now = 0, total = 0;
    for (int i = 0; i < n; i++) {
        now += job[i].t;              // 이 일이 끝나는 시각
        total += now * job[i].w;      // 끝날 때까지 쌓인 벌점
    }
    //]
    cout << total << "\n";
}
