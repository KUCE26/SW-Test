#include <iostream>
using namespace std;

//[fn
int larger(int a, int b) {       // int 두 개를 받아 int 를 돌려준다
    if (a > b) return a;         // return 은 함수를 바로 끝낸다
    return b;
}

void show(int x) {               // 돌려주는 값이 없으면 void
    cout << "max = " << x << "\n";
}
//]

//[main
int main() {
    int a, b, c;
    cin >> a >> b >> c;
    show(larger(larger(a, b), c));
    return 0;
}
//]
