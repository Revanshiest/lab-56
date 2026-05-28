from cffi import FFI
import os

ffibuilder = FFI()

ffibuilder.cdef("""
typedef struct {
    double m[2][2];
    int error;
} mat2x2;

mat2x2 mat_mul(const double* a, int size_a, const double* b, int size_b);
""")

ffibuilder.set_source("_matrix_cffi",
"""
#include "matrix.h"
""",
sources=['../Function/matrix.c'],
include_dirs=['../Function'])

if __name__ == "__main__":
    print("Building CFFI extension...")
    ffibuilder.compile(verbose=True)
