import ctypes
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DLL_PATH = os.path.join(SCRIPT_DIR, '..', 'Function', 'matrix.dll')

try:
    lib = ctypes.CDLL(DLL_PATH)
except OSError:
    raise RuntimeError(f"Could not load library {DLL_PATH}. Ensure it is compiled using Function/build_dll.bat.")

class Mat2x2(ctypes.Structure):
    _fields_ = [
        ("m", (ctypes.c_double * 2) * 2),
        ("error", ctypes.c_int)
    ]

lib.mat_mul.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.c_int]
lib.mat_mul.restype = Mat2x2

def multiply_matrices(a_array, b_array):
    if len(a_array) != 4 or len(b_array) != 4:
        raise ValueError("Arrays must be of length 4")
        
    a_c = (ctypes.c_double * 4)(*a_array)
    b_c = (ctypes.c_double * 4)(*b_array)
    
    result = lib.mat_mul(a_c, 4, b_c, 4)
    if result.error:
        raise RuntimeError("C function returned an error")
        
    return [
        result.m[0][0], result.m[0][1],
        result.m[1][0], result.m[1][1]
    ]
