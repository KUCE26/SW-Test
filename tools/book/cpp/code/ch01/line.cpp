#include <iostream>
#include <string>
using namespace std;

int main() {
    //[mix
    int n;
    cin >> n;               // 수만 읽고 줄바꿈은 남는다
    cin.ignore();           // 남은 줄바꿈 하나를 버린다
    for (int i = 0; i < n; i++) {
        string line;
        getline(cin, line); // 공백까지 포함해 한 줄
        cout << line.size() << " [" << line << "]\n";
    }
    //]
    return 0;
}
