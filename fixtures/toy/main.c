#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "util.h"

int toy_recursive_fib(int n)
{
    if (n < 2) {
        return n;
    }
    return toy_recursive_fib(n - 1) + toy_recursive_fib(n - 2);
}

static void toy_print_words(void)
{
    int i;
    for (i = 0; toy_words[i]; ++i) {
        printf("%s %lu\n", toy_words[i], toy_hash(toy_words[i]));
    }
}

int main(int argc, char **argv)
{
    struct toy_record copy[4];
    int score = argc > 1 ? atoi(argv[1]) : 73;

    memcpy(copy, toy_sample, sizeof copy);
    qsort(copy, 3, sizeof copy[0], toy_compare_records);
    printf("grade: %s\n", toy_grade(score));
    printf("first: %s\n", copy[0].name);
    printf("total: %ld\n", toy_total(copy, 3));
    toy_print_words();
    return toy_clamp(toy_recursive_fib(12), 0, 100);
}
