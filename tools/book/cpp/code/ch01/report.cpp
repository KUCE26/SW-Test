#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    //[main
    int t;
    cin >> t;
    cout << fixed << setprecision(1);      // 한 번만 정하면 된다
    for (int tc = 1; tc <= t; tc++) {
        int n;
        cin >> n;
        int sum = 0;
        for (int i = 0; i < n; i++) {
            int score;
            cin >> score;
            sum += score;
        }
        double avg = (double)sum / n;      // 나누기 전에 실수로
        cout << "#" << tc << " " << sum << " " << avg << "\n";
    }
    //]
    return 0;
}
