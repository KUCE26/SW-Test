#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

//[def
struct Student {
    string name;
    int score;
};

// a 가 b 보다 앞에 와야 하면 true
bool cmp(const Student& a, const Student& b) {
    if (a.score != b.score) return a.score > b.score;  // 점수 큰 순
    return a.name < b.name;                            // 이름순
}
//]

int main() {
//[main
    int n;
    cin >> n;
    vector<Student> v(n);
    for (Student& s : v) cin >> s.name >> s.score;

    sort(v.begin(), v.end(), cmp);
    for (const Student& s : v) {
        cout << s.name << " " << s.score << "\n";
    }
//]
    return 0;
}
