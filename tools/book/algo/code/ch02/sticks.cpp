#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> s(n);
    for (int i = 0; i < n; i++) cin >> s[i];
    //[triple
    int cnt = 0, best = -1;            // -1: 아직 못 찾음
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            for (int k = j + 1; k < n; k++) {
                int sum = s[i] + s[j] + s[k];
                int big = max({s[i], s[j], s[k]});
                if (big >= sum - big) continue;   // 삼각형 아님
                cnt++;
                best = max(best, sum);
            }
    cout << cnt << " " << best << "\n";
    //]
}
