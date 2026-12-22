#include <iostream>
using namespace std;

int main() {
    int coin[3] = {4, 3, 1}, money = 6;
    //[greedy
    int greedy = 0, rest = money;
    for (int i = 0; i < 3; i++) {
        greedy += rest / coin[i];     // 큰 동전부터 되는 만큼
        rest %= coin[i];
    }
    //]
    //[best
    int best[7] = {0};                // best[m]: m 원의 최소 개수
    for (int m = 1; m <= money; m++) {
        best[m] = 1000;
        for (int c : coin)
            if (c <= m && best[m - c] + 1 < best[m])
                best[m] = best[m - c] + 1;
    }
    //]
    cout << greedy << " " << best[money] << "\n";
}
