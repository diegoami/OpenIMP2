#include <string.h>
#include "util.h"

int toy_clamp(int value, int low, int high)
{
    if (value < low) {
        return low;
    }
    if (value > high) {
        return high;
    }
    return value;
}

unsigned long toy_hash(const char *text)
{
    unsigned long hash = 2166136261UL;
    while (*text) {
        hash ^= (unsigned char)*text++;
        hash *= 16777619UL;
    }
    return hash;
}

int toy_compare_records(const void *left, const void *right)
{
    const struct toy_record *a = (const struct toy_record *)left;
    const struct toy_record *b = (const struct toy_record *)right;
    return strcmp(a->name, b->name);
}

const char *toy_grade(int score)
{
    switch (toy_clamp(score / 10, 0, 10)) {
    case 0:
    case 1:
    case 2:
    case 3:
    case 4:
    case 5:
        return "fail";
    case 6:
    case 7:
        return "pass";
    case 8:
        return "merit";
    default:
        return "distinction";
    }
}

long toy_total(const struct toy_record *records, int count)
{
    long sum = 0;
    int i;
    for (i = 0; i < count; ++i) {
        sum += records[i].value;
    }
    return sum;
}
