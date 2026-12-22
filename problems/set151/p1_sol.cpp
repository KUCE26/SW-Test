#include <iostream>
#include <string>
using namespace std;

int main() {
    string name;          // 낱말 하나를 담아요
    int h, m;
    cin >> name >> h >> m;

    cout << "Hello, " << name << "\n";
    cout << "total " << h * 60 + m << "\n";
    return 0;
}
