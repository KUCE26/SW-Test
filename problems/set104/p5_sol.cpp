#include <iostream>
#include <queue>
using namespace std;

int main() {
    int n;
    cin >> n;
    queue<int> line[2];
    int turn = 0;  // 다음에 우선인 줄 (0: A, 1: B)
    bool served = false;
    for (int i = 0; i < n; i++) {
        char cmd;
        cin >> cmd;
        if (cmd == 'S') {
            int pick = turn;
            if (line[pick].empty()) pick = 1 - pick;
            if (line[pick].empty()) continue;
            cout << line[pick].front() << " ";
            line[pick].pop();
            turn = 1 - pick;  // 실제로 받은 줄의 반대
            served = true;
        } else {
            int x;
            cin >> x;
            line[cmd - 'A'].push(x);
        }
    }
    if (!served) cout << -1;
    cout << "\n";
    return 0;
}
