#include <iomanip>
#include <iostream>
#include <string>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    cin.ignore();

    int best = -1;
    string topName;
    cout << fixed << setprecision(1);
    for (int i = 1; i <= n; i++) {
        string name;
        getline(cin, name);       // 이름은 한 줄 전체
        int sum = 0;
        for (int j = 0; j < m; j++) {
            int x;
            cin >> x;
            sum += x;
        }
        cin.ignore();             // 점수 줄 끝의 줄바꿈
        cout << i << ". " << name << ": " << (double)sum / m << "\n";
        if (sum > best) {         // 클 때만 바꿔 동점은 앞사람
            best = sum;
            topName = name;
        }
    }
    cout << "top " << topName << "\n";
    return 0;
}
