#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
typedef vector<string> Board;

void print(const Board& b) {
    for (const string& s : b) cout << s << "\n";
    cout << "\n";
}

//[flip
Board flipLR(Board a) {                  // 좌우 뒤집기
    for (string& s : a) reverse(s.begin(), s.end());
    return a;
}

Board flipUD(Board a) {                  // 상하 뒤집기
    reverse(a.begin(), a.end());         // 줄의 순서를 뒤집음
    return a;
}
//]

//[trans
Board transpose(const Board& a) {
    int n = a.size(), m = a[0].size();
    Board b(m, string(n, '.'));          // 새 판은 M×N
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++) b[r][c] = a[c][r];
    return b;
}
//]

//[rot
Board rotateCW(const Board& a) {         // 시계 방향 90도
    int n = a.size(), m = a[0].size();
    Board b(m, string(n, '.'));
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++) b[r][c] = a[n - 1 - c][r];
    return b;
}
//]

//[shift
string shiftRight(const string& s, int k) {
    int m = s.size();
    k %= m;                              // 한 바퀴는 제자리
    string t = s;
    for (int j = 0; j < m; j++)
        t[(j + k) % m] = s[j];           // j 칸 → j+k 칸
    return t;
}
//]

int main() {
    int n, m;
    cin >> n >> m;
    Board a(n);
    for (string& s : a) cin >> s;
    print(flipLR(a));
    print(flipUD(a));
    print(transpose(a));
    print(rotateCW(a));
    cout << shiftRight(a[0], 4) << "\n";
}
