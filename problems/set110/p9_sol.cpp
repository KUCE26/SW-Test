#include <iostream>
#include <map>
#include <vector>
using namespace std;

int main() {
    int n, k, errorLimit;
    cin >> n >> k >> errorLimit;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    map<int, int> count; // 구간 안 장비 번호별 개수
    int left = 0, errors = 0, bestLength = 0, bestStart = 0;
    for (int right = 0; right < n; right++) {
        if (a[right] == 0) errors++;
        else count[a[right]]++;
        while ((int)count.size() > k || errors > errorLimit) {
            if (a[left] == 0) {
                errors--;
            } else {
                count[a[left]]--;
                if (count[a[left]] == 0) count.erase(a[left]); // 가짓수에서 빼기
            }
            left++;
        }
        if (right - left + 1 > bestLength) {
            bestLength = right - left + 1;
            bestStart = left + 1;
        }
    }
    cout << bestLength << " " << bestStart << "\n";
    return 0;
}
