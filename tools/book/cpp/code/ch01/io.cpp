#include <iostream>
#include <string>
using namespace std;

int main() {
    //[read
    string name;                     // 낱말 하나 (6장)
    int age;
    double height;
    cin >> name >> age >> height;    // 공백 · 줄바꿈 건너뜀

    cout << "name: " << name << "\n";
    cout << "age: " << age << "\n";
    cout << "height: " << height << "\n";
    //]
    return 0;
}
