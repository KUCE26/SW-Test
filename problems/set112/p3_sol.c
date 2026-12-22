#include <stdio.h>

// C 에는 우선순위 큐가 없어서 배열로 힙을 직접 만들어요. 작은 값이 맨 위 heap[1] 이에요
int heap[100005];
int size = 0;

void push(int value) {
    int i = ++size;
    while (i > 1 && value < heap[i / 2]) {  // 부모보다 작으면 위로
        heap[i] = heap[i / 2];
        i /= 2;
    }
    heap[i] = value;
}

void pop(void) {
    int value = heap[size--];  // 마지막 값을 맨 위에서부터 다시 내려 보내요
    int i = 1;
    while (i * 2 <= size) {
        int child = i * 2;
        if (child < size && heap[child + 1] < heap[child]) child++;
        if (heap[child] >= value) break;
        heap[i] = heap[child];
        i = child;
    }
    heap[i] = value;
}

int main(void) {
    int n, k;
    scanf("%d %d", &n, &k);
    // 힙에는 가장 큰 K개만 보관
    for (int i = 0; i < n; i++) {
        int value;
        scanf("%d", &value);
        push(value);
        if (size > k) pop(); // 가장 작은 것 탈락
        if (i > 0) printf(" ");
        if (size < k) printf("-1");
        else printf("%d", heap[1]);
    }
    printf("\n");
    return 0;
}
