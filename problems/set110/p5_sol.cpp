#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    long long target;
    cin >> n >> target;
    vector<long long> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    sort(a.begin(), a.end());
    int left = 0, right = n - 1;
    long long best = a[0] + a[1];
    while (left < right) {
        long long sum = a[left] + a[right];
        long long gap = llabs(sum - target);
        long long bestGap = llabs(best - target);
        if (gap < bestGap || (gap == bestGap && sum < best)) best = sum; // 동점이면 작은 합
        if (sum < target) left++; // 더 커져야 함
        else right--;
    }
    cout << best << "\n";
    return 0;
}
