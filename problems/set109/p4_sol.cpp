#include <algorithm>
#include <cstdlib>
#include <iostream>
using namespace std;

int height[100005];
int spear[100005];

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> height[i];
    for (int i = 0; i < n; i++) cin >> spear[i];
    sort(height, height + n);
    sort(spear, spear + n);
    long long sum = 0;  // int 범위를 넘을 수 있어요
    for (int i = 0; i < n; i++) sum += abs(height[i] - spear[i]);  // 같은 순위끼리
    cout << sum << "\n";
    return 0;
}
