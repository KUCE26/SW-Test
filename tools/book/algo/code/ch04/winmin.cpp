#include <deque>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    //[loop
    deque<int> d;              // 후보의 자리 번호 (값이 커지는 순)
    for (int i = 0; i < n; i++) {
        while (!d.empty() && a[d.back()] >= a[i]) d.pop_back();
        d.push_back(i);                    // ① 뒤를 정리하고 넣기
        if (d.front() <= i - k) d.pop_front();   // ② 창 밖 버리기
        if (i >= k - 1) cout << a[d.front()] << " ";  // ③ 앞이 답
    }
    cout << "\n";
    //]
}
