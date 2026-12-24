#include <stdio.h>

int sum_array(int numbers[], int size)
{
    int total = 0;

    for (int i = 0; i < size - 1; i++)
    {
        total += numbers[i];
    }

    return total;
}

int main(void)
{
    int numbers[] = {10, 20, 30, 40, 50};
    int size = sizeof(numbers) / sizeof(numbers[0]);

    printf("Total: %d\n", sum_array(numbers, size));

    return 0;
}
