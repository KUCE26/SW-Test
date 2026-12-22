#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    long long goal;
    cin >> n >> goal;
    vector<long long> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    long long sum = 0;
    int left = 0, bestLength = 0, bestStart = 0;
    for (int right = 0; right < n; right++) {
        sum += a[right];
        while (sum >= goal) { // 조건을 만족하는 동안 왼쪽을 당김
            int length = right - left + 1;
            if (bestLength == 0 || length < bestLength) { // 같으면 앞의 것 유지
                bestLength = length;
                bestStart = left + 1;
            }
            sum -= a[left];
            left++;
        }
    }
    if (bestLength == 0) cout << 0 << "\n";
    else cout << bestLength << " " << bestStart << "\n";
    return 0;
}
