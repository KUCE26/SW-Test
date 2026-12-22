#include <iostream>
#include <vector>
using namespace std;

int main() {
    //[fast
    ios::sync_with_stdio(false);   // C 입출력과 맞추기 끄기
    cin.tie(nullptr);              // 입력 전에 출력 비우기 끄기
    //]
    //[read
    int n;
    cin >> n;
    vector<int> a(n);              // 칸 n개, 모두 0
    long long sum = 0;             // 합은 int 를 넘을 수 있음
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        sum += a[i];
    }
    //]
    //[count
    int cnt = 0;
    for (int x : a)                // a 의 값을 앞에서부터 하나씩
        if ((long long)x * n > sum) cnt++;   // x > 평균
    cout << sum << " " << cnt << "\n";
    //]
}
