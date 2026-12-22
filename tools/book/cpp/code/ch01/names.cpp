#include <iostream>
#include <string>
using namespace std;

int main() {
    //[main
    int n;
    cin >> n;
    cin.ignore();                  // 첫 줄의 줄바꿈 버리기
    for (int i = 1; i <= n; i++) {
        string name;
        getline(cin, name);        // 이름에 공백이 있다
        int score;
        cin >> score;
        cin.ignore();              // 다음 getline 을 위해
        cout << i << ". " << name << " - " << score << " pt\n";
    }
    //]
    return 0;
}
