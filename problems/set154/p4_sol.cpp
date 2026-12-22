#include <iostream>
using namespace std;

int reversed(int x) {             // 자릿수를 거꾸로
    int result = 0;
    while (x > 0) {
        result = result * 10 + x % 10;
        x /= 10;
    }
    return result;
}

int main() {
    int a, b;
    cin >> a >> b;
    int count = 0, last = -1;
    for (int x = a; x <= b; x++) {
        if (reversed(x) == x) {   // 뒤집어도 같은가
            count++;
            last = x;
        }
    }
    cout << count << "\n" << last << "\n";
    return 0;
}
