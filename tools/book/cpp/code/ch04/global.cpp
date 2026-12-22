#include <iostream>
using namespace std;

//[global
int hits;                    // 전역 변수는 0 으로 시작한다

void hit() {
    hits++;                  // 어느 함수에서나 쓸 수 있다
}

int main() {
    int local = 0;             // 지역 변수는 직접 정한다
    for (int i = 0; i < 5; i++) {
        hit();
        local += i;
    }
    cout << hits << " " << local << "\n";
    return 0;
}
//]
