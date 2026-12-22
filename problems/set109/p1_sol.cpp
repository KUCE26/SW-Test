#include <algorithm>
#include <iostream>
using namespace std;

struct Player {
    int num;
    int score;
};

// a 가 b 보다 앞에 와야 하면 true
bool cmp(const Player &a, const Player &b) {
    if (a.score != b.score) return a.score > b.score;
    return a.num < b.num;
}

Player p[1005];

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> p[i].num >> p[i].score;
    sort(p, p + n, cmp);
    for (int i = 0; i < n; i++) {
        if (i > 0) cout << " ";
        cout << p[i].num;
    }
    cout << "\n";
    return 0;
}
