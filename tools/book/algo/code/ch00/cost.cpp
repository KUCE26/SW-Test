#include <iostream>
using namespace std;

int main() {
    //[count
    for (int n : {10, 100, 1000}) {
        long long one = 0, two = 0;
        for (int i = 0; i < n; i++) one++;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++) two++;
        cout << n << " " << one << " " << two << "\n";
    }
    //]
    //[over
    int w = 100000, h = 100000;
    long long area = (long long)w * h;   // 곱하기 전에 넓힘
    cout << area << "\n";
    //]
}
