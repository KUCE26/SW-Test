#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, x;
    cin >> n >> x;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    //[mask
    int ways = 0;
    for (int mask = 0; mask < (1 << n); mask++) {   // 2^n 가지
        int sum = 0;
        for (int i = 0; i < n; i++)
            if (mask & (1 << i)) sum += a[i];       // i번이 들어 있음
        if (sum != x) continue;
        ways++;
        for (int i = 0; i < n; i++)
            if (mask & (1 << i)) cout << a[i] << " ";
        cout << "\n";
    }
    cout << ways << "\n";
    //]
}
