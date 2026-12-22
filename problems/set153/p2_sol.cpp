#include <iostream>
using namespace std;

int main() {
    int price[5];
    for (int& x : price) cin >> x;   // 칸에 직접 읽기

    for (int& x : price) x *= 2;     // 참조라서 칸이 바뀜

    int sum = 0;
    for (int x : price) {            // 보기만 하면 값으로
        cout << x << " ";
        sum += x;
    }
    cout << "\n" << sum << "\n";
    return 0;
}
