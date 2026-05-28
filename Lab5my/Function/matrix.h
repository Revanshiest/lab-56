#ifndef MATRIX_H
#define MATRIX_H

#ifdef _WIN32
#define DLL_EXPORT __declspec(dllexport)
#else
#define DLL_EXPORT
#endif

typedef struct {
  double m[2][2];
  int error;
} mat2x2;

DLL_EXPORT mat2x2 mat_mul(const double *a, int size_a, const double *b,
                          int size_b);

#endif
