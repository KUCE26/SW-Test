#include <iostream>
#include <string>
using namespace std;

struct Device {
    string name;
    int speed;
    int memory;
};

int main() {
    Device d;
    cin >> d.name >> d.speed >> d.memory;
    d.speed += 5;  // 점을 찍어 안의 값을 고쳐요
    cout << d.name << " " << d.speed << " " << d.memory << "\n";
    cout << d.speed + d.memory << "\n";
    return 0;
}
