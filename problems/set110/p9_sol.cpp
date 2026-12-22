#include <iostream>
#include <map>
#include <vector>
using namespace std;

int main() {
    int n, k, jokerLimit;
    cin >> n >> k >> jokerLimit;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    map<int, int> count; // 구간 안 무늬별 장수
    int left = 0, jokers = 0, bestLength = 0, bestStart = 0;
    for (int right = 0; right < n; right++) {
        if (a[right] == 0) jokers++;
        else count[a[right]]++;
        while ((int)count.size() > k || jokers > jokerLimit) {
            if (a[left] == 0) {
                jokers--;
            } else {
                count[a[left]]--;
                if (count[a[left]] == 0) count.erase(a[left]); // 종류에서 빼기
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
