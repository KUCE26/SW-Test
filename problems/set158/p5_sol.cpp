#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Player {
    string name;
    int win, lost;
};

bool cmp(const Player& a, const Player& b) {
    if (a.win != b.win) return a.win > b.win;      // 승수 많은 순
    if (a.lost != b.lost) return a.lost < b.lost;  // 실점 적은 순
    return a.name < b.name;
}

int main() {
    int n;
    cin >> n;
    vector<Player> v(n);
    for (Player& p : v) cin >> p.name >> p.win >> p.lost;

    sort(v.begin(), v.end(), cmp);
    for (int i = 0; i < n; i++) cout << i + 1 << " " << v[i].name << "\n";
    return 0;
}
