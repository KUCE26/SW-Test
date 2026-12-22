#include <algorithm>
#include <iostream>
using namespace std;

int w[100000];

int main() {
    int n, limit;
    cin >> n >> limit;
    for (int i = 0; i < n; i++) cin >> w[i];
    //[pair
    sort(w, w + n);
    int light = 0, heavy = n - 1, boat = 0;
    while (light <= heavy) {
        // 가장 무거운 사람 옆에 가장 가벼운 사람이 탈 수 있는가
        if (light < heavy && w[light] + w[heavy] <= limit) light++;
        heavy--;                  // 무거운 사람은 이번에 건넌다
        boat++;
    }
    //]
    cout << boat << "\n";
}
