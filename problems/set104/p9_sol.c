#include <stdio.h>

int h[100005];
// 덱 대신 배열: head 가 맨 앞, tail - 1 이 맨 뒤
int mx[100005], mn[100005];  // 번호 저장: 맨 앞이 구간의 최댓값 / 최솟값

int main(void) {
    int n, d;
    scanf("%d %d", &n, &d);
    for (int i = 0; i < n; i++) scanf("%d", &h[i]);
    int mxHead = 0, mxTail = 0, mnHead = 0, mnTail = 0;
    int left = 0, best = 0, start = 0;
    for (int r = 0; r < n; r++) {
        if (h[r] == 0) {  // 측정 실패 지점 다음부터 새로 시작
            mxHead = mxTail;
            mnHead = mnTail;
            left = r + 1;
            continue;
        }
        while (mxHead < mxTail && h[mx[mxTail - 1]] <= h[r]) mxTail--;
        while (mnHead < mnTail && h[mn[mnTail - 1]] >= h[r]) mnTail--;
        mx[mxTail++] = r;
        mn[mnTail++] = r;
        while (h[mx[mxHead]] - h[mn[mnHead]] > d) {
            left++;
            if (mx[mxHead] < left) mxHead++;
            if (mn[mnHead] < left) mnHead++;
        }
        if (r - left + 1 > best) {  // 더 길 때만 바꾸면 앞의 것이 남아요
            best = r - left + 1;
            start = left + 1;
        }
    }
    printf("%d %d\n", best, start);
    return 0;
}
