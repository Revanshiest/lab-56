# cython: language_level=3

cdef extern from "../Function/matrix.h":
    ctypedef struct mat2x2:
        double m[2][2]
        int error
        
    mat2x2 mat_mul(const double* a, int size_a, const double* b, int size_b)

def multiply_matrices(list a_list, list b_list):
    if len(a_list) != 4 or len(b_list) != 4:
        raise ValueError("Arrays must be of length 4")
        
    cdef double a[4]
    cdef double b[4]
    
    for i in range(4):
        a[i] = a_list[i]
        b[i] = b_list[i]
        
    cdef mat2x2 result = mat_mul(a, 4, b, 4)
    
    if result.error:
        raise RuntimeError("C function returned an error")
        
    return [
        result.m[0][0], result.m[0][1],
        result.m[1][0], result.m[1][1]
    ]
