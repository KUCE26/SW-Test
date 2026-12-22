#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

int main() {
//[main
    int target = 10;
    vector<int> v = {3, 14, 9, 11, 20};
    sort(v.begin(), v.end(), [target](int a, int b) {
        int da = abs(a - target), db = abs(b - target);
        if (da != db) return da < db;   // target 에 가까운 순
        return a < b;                   // 같으면 작은 수
    });
    for (int x : v) cout << x << " ";   // 9 11 14 3 20
    cout << "\n";
//]
    return 0;
}
