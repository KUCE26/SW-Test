#include <iostream>
using namespace std;

void addBonus(int& score, int bonus) {
    score += bonus;
}

int main() {
    int a, b, bonus;
    cin >> a >> b >> bonus;
    if (a < b) {
        addBonus(a, bonus);
    } else if (b < a) {
        addBonus(b, bonus);
    } else {
        addBonus(a, bonus);
        addBonus(b, bonus);
    }
    cout << a << " " << b << "\n";
    return 0;
}
