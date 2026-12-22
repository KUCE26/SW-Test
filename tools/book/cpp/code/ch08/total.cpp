#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

//[def
struct Score {
    string name;
    int math, eng;
    int total() const { return math + eng; }
};

// 총점이 큰 순, 같으면 수학이 큰 순, 그다음 이름순
bool before(const Score& a, const Score& b) {
    if (a.total() != b.total()) return a.total() > b.total();
    if (a.math != b.math) return a.math > b.math;
    return a.name < b.name;
}
//]

int main() {
    int n;
    cin >> n;
    vector<Score> v(n);
    for (Score& s : v) cin >> s.name >> s.math >> s.eng;

//[main
    sort(v.begin(), v.end(), before);
    for (const Score& s : v) {
        cout << s.name << " " << s.total() << "\n";
    }
//]
    return 0;
}
