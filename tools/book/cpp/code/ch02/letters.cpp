#include <iostream>
using namespace std;

int main() {
    //[chars
    char c;
    cin >> c;                       // 글자 하나
    cout << c - 'a' << "\n";        // 'a' 에서 몇 칸
    cout << c + 1 << "\n";          // int 로 계산된다
    cout << char(c + 1) << "\n";    // 다시 글자로
    //]
    return 0;
}
