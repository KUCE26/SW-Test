#include <stdio.h>

// C 에는 우선순위 큐가 없어서 배열로 힙을 직접 만들어요. 작은 값이 맨 위 heap[1] 이에요
long long heap[100005];
int size = 0;

void push(long long value) {
    int i = ++size;
    while (i > 1 && value < heap[i / 2]) {  // 부모보다 작으면 위로
        heap[i] = heap[i / 2];
        i /= 2;
    }
    heap[i] = value;
}

void pop(void) {
    long long value = heap[size--];  // 마지막 값을 맨 위에서부터 다시 내려 보내요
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
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        long long value;
        scanf("%lld", &value);
        push(value);
    }
    long long total = 0;
    while (size > 1) {
        long long first = heap[1]; // 가장 작은 둘
        pop();
        long long second = heap[1];
        pop();
        total += first + second;
        push(first + second); // 합친 블록도 다시 후보
    }
    printf("%lld\n", total);
    return 0;
}
