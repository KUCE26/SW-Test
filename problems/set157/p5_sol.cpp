#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Student {
    string name;
    int a, b;
    int total() const { return a + b; }
};

int main() {
    int n;
    cin >> n;
    vector<Student> v(n);
    int sum = 0;
    for (Student& g : v) {
        cin >> g.name >> g.a >> g.b;
        sum += g.total();
    }
    int cnt = 0;
    for (const Student& g : v) {
        if (g.total() * n >= sum) {  // 나눗셈 없이 평균과 견주기
            cout << g.name << " " << g.total() << "\n";
            cnt++;
        }
    }
    cout << cnt << "\n";
    return 0;
}
