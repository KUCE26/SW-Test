#include <iostream>
using namespace std;

int main() {
    int x;
    int count = 0, sum = 0, best = 0;
    while (cin >> x) {
        count++;
        sum += x;
        if (x > best) best = x;
    }
    cout << count << " " << sum << " " << best << "\n";
    return 0;
}
