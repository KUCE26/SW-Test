#include <iostream>
using namespace std;

int main() {
    //[bounce
    int w, pos, t;
    cin >> w >> pos >> t;            // 칸 0 … w-1
    int dir = 1;                     // +1 오른쪽, -1 왼쪽
    for (int s = 1; s <= t; s++) {
        if (pos + dir < 0 || pos + dir >= w)
            dir = -dir;              // 먼저 방향을 뒤집고
        pos += dir;                  // 그다음 움직인다
        cout << pos << " ";
    }
    cout << "\n";
    //]
}
