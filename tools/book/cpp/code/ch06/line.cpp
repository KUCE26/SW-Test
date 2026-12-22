#include <iostream>
#include <string>
using namespace std;

int main() {
//[main
    int n;
    cin >> n;
    cin.ignore();                // 수 뒤에 남은 줄바꿈 버리기
    for (int i = 0; i < n; i++) {
        string s;
        getline(cin, s);         // 공백까지 한 줄 전부
        cout << s.size() << ": " << s << "\n";
    }
//]
    return 0;
}
