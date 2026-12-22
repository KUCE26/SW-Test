#include <iostream>
#include <string>
using namespace std;

int main() {
    int n;
    cin >> n;
    cin.ignore();            // 남은 줄바꿈 버리기

    int total = 0;
    for (int i = 1; i <= n; i++) {
        string line;
        getline(cin, line);  // 공백까지 한 줄
        int len = line.size();
        total += len;
        cout << i << " (" << len << ") " << line << "\n";
    }
    cout << "total " << total << "\n";
    return 0;
}
