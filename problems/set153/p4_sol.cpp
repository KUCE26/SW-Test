#include <iostream>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;

    int count = 0, first = 0, last = 0;
    for (int x = a; x <= b; x++) {
        if (x < 2) continue;              // 1은 소수가 아님
        bool prime = true;
        for (int d = 2; d * d <= x; d++) {
            if (x % d == 0) {
                prime = false;
                break;                    // 약수를 찾으면 끝
            }
        }
        if (!prime) continue;
        if (count == 0) first = x;
        last = x;
        count++;
    }

    cout << count << "\n";
    if (count == 0) cout << "none" << "\n";
    else cout << first << " " << last << "\n";
    return 0;
}
