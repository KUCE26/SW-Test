#include <iostream>
using namespace std;

int a[100000];

int main() {
    int n;
    long long limit;
    cin >> n >> limit;
    for (int i = 0; i < n; i++) cin >> a[i];   // 모두 양수
    //[loop
    int left = 0, best = 0;
    long long sum = 0;
    for (int right = 0; right < n; right++) {
        sum += a[right];              // 오른쪽 끝을 넣는다
        while (sum > limit)           // 넘치면 왼쪽 끝을 뺀다
            sum -= a[left++];
        if (right - left + 1 > best) best = right - left + 1;
    }
    //]
    cout << best << "\n";
}
