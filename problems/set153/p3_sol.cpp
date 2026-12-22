#include <iostream>
using namespace std;

int main() {
    int x;
    int count = 0, sum = 0;
    while (cin >> x) {
        if (x == 0) break;
        if (x < 0) continue;
        count++;
        sum += x;
    }
    cout << count << " " << sum << "\n";
    return 0;
}
