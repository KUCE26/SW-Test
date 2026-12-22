#include <iostream>
#include <queue>
using namespace std;

int main() {
    int n;
    cin >> n;
    queue<int> belt[2];
    int turn = 0;  // 다음에 우선인 벨트 (0: A, 1: B)
    bool checked = false;
    for (int i = 0; i < n; i++) {
        char cmd;
        cin >> cmd;
        if (cmd == 'S') {
            int pick = turn;
            if (belt[pick].empty()) pick = 1 - pick;
            if (belt[pick].empty()) continue;
            cout << belt[pick].front() << " ";
            belt[pick].pop();
            turn = 1 - pick;  // 실제로 검사한 벨트의 반대
            checked = true;
        } else {
            int x;
            cin >> x;
            belt[cmd - 'A'].push(x);
        }
    }
    if (!checked) cout << -1;
    cout << "\n";
    return 0;
}
