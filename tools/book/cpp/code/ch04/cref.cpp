#include <iostream>
#include <string>
using namespace std;

//[fn
int countA(const string& s) {   // 복사하지 않고 읽기만
    int n = 0;
    for (char c : s) {
        if (c == 'a') n++;
    }
    return n;
}
//]

int main() {
    //[call
    string word;
    cin >> word;
    cout << countA(word) << "\n";
    //]
    return 0;
}
