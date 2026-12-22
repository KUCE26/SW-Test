#include <iostream>
#include <string>
#include <vector>
using namespace std;

//[def
struct Player {
    string name;
    int score;
    int time;
};

// a 가 b 보다 앞서는가: 점수가 높고, 같으면 시간이 짧게
bool better(const Player& a, const Player& b) {
    if (a.score != b.score) return a.score > b.score;
    return a.time < b.time;
}
//]

int main() {
//[main
    int n;
    cin >> n;
    vector<Player> v(n);
    for (Player& p : v) cin >> p.name >> p.score >> p.time;

    Player best = v[0];
    for (const Player& p : v) {
        if (better(p, best)) best = p;   // 더 앞설 때만
    }
    cout << best.name << "\n";
//]
    return 0;
}
