#include <iostream>
#include <vector>
using namespace std;

int main() {
//[main
    int n, target;
    cin >> n >> target;
    vector<int> v(n);
    for (int& x : v) cin >> x;

    int found = 0;
    for (int mask = 0; mask < (1 << n); mask++) {  // 모든 고르기
        int sum = 0;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) sum += v[i];      // i번을 골랐다
        }
        if (sum == target) found++;
    }
    cout << found << "\n";
//]
    return 0;
}
