#include <algorithm>
#include <iostream>
using namespace std;

int red[100005];
int white[100005];

int main() {
    int a, b, limit;
    cin >> a >> b >> limit;
    for (int i = 0; i < a; i++) cin >> red[i];
    for (int i = 0; i < b; i++) cin >> white[i];
    sort(red, red + a);
    sort(white, white + b);
    int pairs = 0;
    int i = 0;      // 가장 가벼운 빨간 팀부터
    int j = b - 1;  // 가장 무거운 흰 팀부터
    while (i < a && j >= 0) {
        if (red[i] + white[j] <= limit) {
            pairs++;
            i++;
            j--;
        } else {
            j--;  // 누구와도 못 타는 흰 팀은 혼자
        }
    }
    cout << a + b - pairs << "\n";  // 짝 하나마다 한 번 덜 건너요
    return 0;
}
