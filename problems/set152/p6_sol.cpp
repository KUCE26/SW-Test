#include <iostream>
using namespace std;

int main() {
    int t;
    cin >> t;
    for (int tc = 1; tc <= t; tc++) {
        int w, h, s, p, c;
        long long budget;
        cin >> w >> h >> s >> p >> c >> budget;

        // 가로, 세로를 따로 올림해요
        long long across = (w + s - 1) / s;
        long long down = (h + s - 1) / s;
        long long tiles = across * down;

        long long packs = (tiles + p - 1) / p;   // 묶음도 올림
        long long cost = packs * c;
        long long left = packs * p - tiles;

        cout << "#" << tc << " " << tiles << " " << packs << " ";
        cout << cost << " " << left << " ";
        cout << (cost <= budget ? "OK" : "NO") << "\n";
    }
    return 0;
}
