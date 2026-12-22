#include <iostream>
#include <vector>
using namespace std;

//[pack
// 0 은 빈칸. 수를 왼쪽으로 모은다. 순서는 그대로
void packLeft(vector<int>& row) {
    int put = 0;                        // 다음에 놓일 자리
    for (int i = 0; i < (int)row.size(); i++) {
        if (row[i] == 0) continue;
        int x = row[i];
        row[i] = 0;                     // 옛 자리를 먼저 비우고
        row[put++] = x;                 // 새 자리에 놓는다
    }
}
//]

int main() {
    int n;
    cin >> n;
    vector<int> row(n);
    for (int i = 0; i < n; i++) cin >> row[i];
    packLeft(row);
    for (int x : row) cout << x << " ";
    cout << "\n";
}
