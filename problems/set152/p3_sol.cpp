#include <iostream>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    int pots = (n + k - 1) / k;
    cout << pots << "\n";
    cout << pots * k - n << "\n";
    return 0;
}
