#include <iostream>
#include <utility>
using namespace std;

//[fn
void byValue(int a, int b) {     // 복사본을 바꾼다
    int t = a; a = b; b = t;
}
void byPointer(int* a, int* b) { // C 방식: 주소를 받는다
    int t = *a; *a = *b; *b = t;
}
void byRef(int& a, int& b) {     // 참조: 원래 변수의 다른 이름
    int t = a; a = b; b = t;
}
//]

int main() {
    //[call
    int x, y;
    cin >> x >> y;
    byValue(x, y);
    cout << x << " " << y << "\n";
    byPointer(&x, &y);           // 주소를 넘긴다
    cout << x << " " << y << "\n";
    byRef(x, y);                 // 그냥 넘긴다
    cout << x << " " << y << "\n";
    swap(x, y);                  // 표준 라이브러리의 swap
    cout << x << " " << y << "\n";
    //]
    return 0;
}
