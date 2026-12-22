#include <iostream>
using namespace std;

int main() {
    //[main
    int sec;
    cin >> sec;
    int h = sec / 3600;          // 통째로 들어가는 시간
    int m = sec % 3600 / 60;     // 시간을 빼고 남은 분
    int s = sec % 60;            // 분을 빼고 남은 초
    cout << h << " " << m << " " << s << "\n";
    //]
    return 0;
}
