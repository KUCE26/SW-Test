#include <iostream>
using namespace std;

//[const
const int MAXN = 100;          // 바꿀 수 없는 값
int scores[MAXN];              // 배열 크기로 쓸 수 있다
//]

int main() {
    //[auto
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> scores[i];

    auto total = 0LL;                    // long long 이 된다
    for (int i = 0; i < n; i++) total += scores[i];
    auto avg = (double)total / n;        // double 이 된다
    cout << total << " " << avg << "\n";
    cout << (avg >= 60 ? "pass" : "fail") << "\n";
    //]
    return 0;
}
