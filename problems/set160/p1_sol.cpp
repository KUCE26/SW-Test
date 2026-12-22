#include <iostream>
using namespace std;

void addTen(int* p) {
    *p += 10;  // 가리키는 칸을 고쳐요
}

int main() {
    int a, b;
    cin >> a >> b;

    int* p = &a;  // a 의 주소
    addTen(p);
    p = &b;       // 이번에는 b 를 가리켜요
    *p *= 2;

    cout << a << " " << b << "\n";
    cout << a + b << "\n";
    return 0;
}
