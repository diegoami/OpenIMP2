/* OpenIMP2 original toy program. Invented for tooling tests; unrelated to any game. */
#ifndef TOY_UTIL_H
#define TOY_UTIL_H

#define TOY_NAME_MAX 32

struct toy_record {
    int key;
    char name[TOY_NAME_MAX];
    long value;
};

int toy_clamp(int value, int low, int high);
unsigned long toy_hash(const char *text);
int toy_compare_records(const void *left, const void *right);
const char *toy_grade(int score);
long toy_total(const struct toy_record *records, int count);
int toy_recursive_fib(int n);

extern const struct toy_record toy_sample[4];
extern const char *const toy_words[4];

#endif
