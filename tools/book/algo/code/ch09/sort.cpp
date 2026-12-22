#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

//[cmp
struct Student {
    string name;
    int score, age;
};

// a 가 b 보다 앞에 서야 하면 true
bool cmp(const Student &a, const Student &b) {
    if (a.score != b.score) return a.score > b.score; // 큰 점수
    if (a.age != b.age) return a.age < b.age;       // 어린 쪽
    return a.name < b.name;                         // 사전 순
}
//]

Student s[100];

//[main
int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++)
        cin >> s[i].name >> s[i].score >> s[i].age;
    sort(s, s + n, cmp);          // s[0] 부터 s[n-1] 까지 정렬
    for (int i = 0; i < n; i++) cout << s[i].name << " ";
    cout << "\n";
}
//]
