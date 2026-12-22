#include <iostream>
using namespace std;

int main() {
    //[range
    int a[4] = {1, 2, 3, 4};

    for (int x : a) x *= 10;            // 복사본을 바꾼다
    for (int x : a) cout << x << " ";
    cout << "\n";

    for (int& x : a) x *= 10;           // 원래 칸을 바꾼다
    for (int x : a) cout << x << " ";
    cout << "\n";
    //]
    return 0;
}
