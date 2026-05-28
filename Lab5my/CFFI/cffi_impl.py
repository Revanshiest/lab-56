try:
    from _matrix_cffi import ffi, lib
except ImportError:
    raise RuntimeError("CFFI module not built. Please run cffi_build.py first.")

def multiply_matrices(a_array, b_array):
    if len(a_array) != 4 or len(b_array) != 4:
        raise ValueError("Arrays must be of length 4")
        
    a_c = ffi.new("double[]", a_array)
    b_c = ffi.new("double[]", b_array)
    
    result = lib.mat_mul(a_c, 4, b_c, 4)
    
    if result.error:
        raise RuntimeError("C function returned an error")
        
    return [
        result.m[0][0], result.m[0][1],
        result.m[1][0], result.m[1][1]
    ]
