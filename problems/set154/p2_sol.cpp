#include <iostream>
using namespace std;

void change(int& a, int& b) {   // 원래 변수를 바꿈
    int temp = a;
    a = b;
    b = temp;
}

int main() {
    int x, y, z;
    cin >> x >> y >> z;
    if (x > y) change(x, y);
    if (y > z) change(y, z);
    if (x > y) change(x, y);
    cout << x << " " << y << " " << z << "\n";
    return 0;
}
