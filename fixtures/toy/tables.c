#include "util.h"

/* A deliberately non-trivial data table: numbers, strings and pointers. */
const struct toy_record toy_sample[4] = {
    {3, "gamma", 30},
    {1, "alpha", 10},
    {2, "beta", 20},
    {0, "", 0},
};

const char *const toy_words[4] = {
    "one",
    "two",
    "three",
    0,
};
