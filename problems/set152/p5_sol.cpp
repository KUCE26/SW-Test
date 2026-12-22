#include <iostream>
using namespace std;

int main() {
    long long n, s, k;
    cin >> n >> s >> k;

    // 0번부터 세고, 음수 나머지를 바로잡아요
    long long pos = ((s - 1 + k % n) % n + n) % n + 1;

    cout << pos << "\n";
    cout << (pos % 2 == 1 ? "odd" : "even") << "\n";
    return 0;
}
