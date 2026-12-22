#include <algorithm>
#include <functional>
#include <iostream>
#include <map>
#include <queue>
#include <set>
#include <stack>
#include <string>
#include <vector>
using namespace std;

void print(const vector<int>& v) {
    for (int x : v) cout << x << " ";
    cout << "\n";
}

//[cmp
struct Player {
    string name;
    int score, time;
};

bool better(const Player& a, const Player& b) {
    if (a.score != b.score) return a.score > b.score;  // 큰 점수
    if (a.time != b.time) return a.time < b.time;      // 짧은 시간
    return a.name < b.name;                            // 사전순
}
//]

int main() {
    //[vector
    vector<int> v = {4, 1, 5, 1};
    v.push_back(3);                        // 뒤에 붙이기
    cout << v.size() << " " << v.back() << "\n";
    sort(v.begin(), v.end());              // 작은 것부터
    print(v);
    sort(v.begin(), v.end(), greater<int>());   // 큰 것부터
    print(v);
    //]
    //[play
    vector<Player> p = {{"cat", 80, 50}, {"dog", 95, 70},
                        {"ant", 80, 40}, {"bee", 80, 50}};
    sort(p.begin(), p.end(), better);
    for (const Player& x : p) cout << x.name << " ";
    cout << "\n";
    //]
    //[pair
    vector<pair<int, int>> xy = {{3, 9}, {1, 7}, {3, 2}};
    sort(xy.begin(), xy.end());    // first, 같으면 second
    for (auto& e : xy) cout << e.first << "," << e.second << " ";
    cout << "\n";
    //]
    //[stack
    stack<int> st;
    queue<int> q;
    for (int x = 1; x <= 3; x++) {
        st.push(x);
        q.push(x);
    }
    while (!st.empty()) {          // 나중에 넣은 것부터
        cout << st.top() << " ";
        st.pop();
    }
    cout << "/ ";
    while (!q.empty()) {           // 먼저 넣은 것부터
        cout << q.front() << " ";
        q.pop();
    }
    cout << "\n";
    //]
    //[map
    map<string, int> age;
    age["tom"] = 20;
    age["amy"] = 19;
    age["tom"]++;                  // 있는 값 바꾸기
    for (auto& kv : age)           // 키의 사전순
        cout << kv.first << "=" << kv.second << " ";
    cout << "\n";

    set<int> s = {5, 2, 5, 9, 2};  // 겹치는 값은 하나만
    cout << s.size() << " " << s.count(9) << " " << s.count(4) << "\n";
    //]
}
