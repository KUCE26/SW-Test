#include <algorithm>
#include <cstdlib>
#include <iostream>
using namespace std;

int shaft[100005];
int bearing[100005];

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> shaft[i];
    for (int i = 0; i < n; i++) cin >> bearing[i];
    sort(shaft, shaft + n);
    sort(bearing, bearing + n);
    long long sum = 0;  // int 범위를 넘을 수 있어요
    for (int i = 0; i < n; i++) sum += abs(shaft[i] - bearing[i]);  // 같은 순위끼리
    cout << sum << "\n";
    return 0;
}
