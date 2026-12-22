#include <iostream>
using namespace std;

int main() {
    //[switch
    int n;
    cin >> n;                    // 명령 개수
    int pos = 0;
    for (int i = 0; i < n; i++) {
        char cmd;
        cin >> cmd;
        switch (cmd) {
            case 'R':
                pos++;
                break;           // 여기서 switch 를 나간다
            case 'L':
                pos--;
                break;
            default:             // 그 밖의 모든 글자
                break;
        }
    }
    cout << pos << "\n";
    //]
    return 0;
}
