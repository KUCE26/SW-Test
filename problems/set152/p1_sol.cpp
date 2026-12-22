#include <iostream>
using namespace std;

int main() {
    int sec;
    cin >> sec;

    int h = sec / 3600;          // 시
    int m = sec % 3600 / 60;     // 분
    int s = sec % 60;            // 초
    cout << h << " " << m << " " << s << "\n";
    return 0;
}
