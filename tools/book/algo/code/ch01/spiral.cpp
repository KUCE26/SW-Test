#include <iostream>
using namespace std;

int main() {
    int n, m, a[50][50];
    cin >> n >> m;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) cin >> a[r][c];
    //[loop
    int top = 0, bot = n - 1, lef = 0, rig = m - 1;
    while (top <= bot && lef <= rig) {
        for (int c = lef; c <= rig; c++) cout << a[top][c] << " ";
        for (int r = top + 1; r <= bot; r++) cout << a[r][rig] << " ";
        if (top < bot)                       // 아랫줄이 따로 있을 때
            for (int c = rig - 1; c >= lef; c--)
                cout << a[bot][c] << " ";
        if (lef < rig)                       // 왼쪽 줄이 따로 있을 때
            for (int r = bot - 1; r > top; r--)
                cout << a[r][lef] << " ";
        top++, bot--, lef++, rig--;          // 한 겹 안으로
    }
    cout << "\n";
    //]
}
