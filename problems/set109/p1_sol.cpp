#include <algorithm>
#include <iostream>
using namespace std;

struct Student {
    int num;
    int score;
};

// a 가 b 보다 앞에 와야 하면 true
bool cmp(const Student &a, const Student &b) {
    if (a.score != b.score) return a.score > b.score;
    return a.num < b.num;
}

Student s[1005];

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> s[i].num >> s[i].score;
    sort(s, s + n, cmp);
    for (int i = 0; i < n; i++) {
        if (i > 0) cout << " ";
        cout << s[i].num;
    }
    cout << "\n";
    return 0;
}
