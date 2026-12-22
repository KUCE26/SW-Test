#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

//[score
int score(const vector<int>& v) {        // 이웃한 두 수의 차의 합
    int s = 0;
    for (int i = 0; i + 1 < (int)v.size(); i++)
        s += abs(v[i] - v[i + 1]);
    return s;
}
//]

int main() {
    int n;
    cin >> n;
    vector<int> v(n);
    for (int i = 0; i < n; i++) cin >> v[i];
    //[perm
    sort(v.begin(), v.end());            // 가장 앞선 순서에서 시작
    int best = -1;
    vector<int> pick;
    do {
        int s = score(v);
        if (s > best) {                  // 더 클 때만 저장
            best = s;
            pick = v;
        }
    } while (next_permutation(v.begin(), v.end()));
    //]
    cout << best << "\n";
    for (int x : pick) cout << x << " ";
    cout << "\n";
}
