#include <algorithm>
#include <iostream>
using namespace std;

int boxA[100005];
int boxB[100005];

int main() {
    int a, b, limit;
    cin >> a >> b >> limit;
    for (int i = 0; i < a; i++) cin >> boxA[i];
    for (int i = 0; i < b; i++) cin >> boxB[i];
    sort(boxA, boxA + a);
    sort(boxB, boxB + b);
    int pairs = 0;
    int i = 0;      // 1번 창고의 가장 가벼운 상자부터
    int j = b - 1;  // 2번 창고의 가장 무거운 상자부터
    while (i < a && j >= 0) {
        if (boxA[i] + boxB[j] <= limit) {
            pairs++;
            i++;
            j--;
        } else {
            j--;  // 짝이 없는 2번 창고 상자는 혼자
        }
    }
    cout << a + b - pairs << "\n";  // 짝 하나마다 한 번 덜 올라가요
    return 0;
}
