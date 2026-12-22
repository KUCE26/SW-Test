#include <algorithm>
#include <iostream>
using namespace std;

int main() {
    int n;
    int first[8], t[8][8];
    cin >> n;
    for (int i = 0; i < n; i++) cin >> first[i];
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            cin >> t[i][j];

    int order[8], answer[8];
    for (int i = 0; i < n; i++) order[i] = i;  // 오름차순에서 시작
    int best = 1000000;
    do {
        int sum = first[order[0]];
        for (int i = 0; i + 1 < n; i++) sum += t[order[i]][order[i + 1]];
        if (sum < best) {  // 사전순으로 보므로 처음 것이 남아요
            best = sum;
            for (int i = 0; i < n; i++) answer[i] = order[i];
        }
    } while (next_permutation(order, order + n));

    cout << best << "\n";
    for (int i = 0; i < n; i++) {
        if (i > 0) cout << " ";
        cout << answer[i] + 1;
    }
    cout << "\n";
    return 0;
}
