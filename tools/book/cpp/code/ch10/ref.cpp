#include <iostream>
using namespace std;

//[def
void addByPointer(int* p) {   // 주소를 받는다
    if (p != nullptr) *p += 1;
}

void addByRef(int& r) {       // 원본의 다른 이름을 받는다
    r += 1;
}
//]

int main() {
//[use
    int n = 10;
    addByPointer(&n);         // 부를 때 & 가 필요하다
    addByRef(n);              // 그냥 넘긴다
    cout << n << "\n";        // 12
//]
    return 0;
}
