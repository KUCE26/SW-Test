#include <algorithm>
#include <iostream>
using namespace std;

int a[100000];

int main() {
    int n, t;
    cin >> n >> t;
    for (int i = 0; i < n; i++) cin >> a[i];
    //[count
    sort(a, a + n);
    int left = 0, right = n - 1;
    long long count = 0;          // 쌍은 int 를 넘을 수 있다
    while (left < right) {
        if (a[left] + a[right] <= t) {
            count += right - left;  // left 의 짝이 한꺼번에 확정
            left++;
        } else {
            right--;                // a[right] 는 짝이 없다
        }
    }
    //]
    cout << count << "\n";
}
