#include <iostream>
#include <utility>
using namespace std;

const long long LIMIT = 1000000000;

long long flip(long long x) {      // 자릿수 뒤집기
    long long result = 0;
    while (x > 0) {
        result = result * 10 + x % 10;
        x /= 10;
    }
    return result;
}

// 실행했으면 true, 넘쳐서 안 했으면 false
bool apply(char cmd, long long x, long long& screen, long long& memory) {
    if (cmd == 'S') {
        swap(screen, memory);
        return true;
    }
    long long next = screen;
    if (cmd == 'A') next = screen + x;
    if (cmd == 'M') next = screen * x;
    if (cmd == 'R') next = flip(screen);
    if (next > LIMIT) return false;
    screen = next;
    return true;
}

int main() {
    long long screen, memory = 0;
    int n, skipped = 0;
    cin >> screen >> n;
    for (int i = 0; i < n; i++) {
        char cmd;
        long long x;
        cin >> cmd >> x;
        if (!apply(cmd, x, screen, memory)) skipped++;
    }
    cout << screen << " " << memory << "\n" << skipped << "\n";
    return 0;
}
