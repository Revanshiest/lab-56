#include "matrix.h"

mat2x2 mat_mul(const double *a, int size_a, const double *b, int size_b) {
  mat2x2 result;

  for (int i = 0; i < 2; i++) {
    for (int j = 0; j < 2; j++) {
      result.m[i][j] = 0.0;
    }
  }

  if (!a || !b || size_a != 4 || size_b != 4) {
    result.error = 1;
    return result;
  }

  result.m[0][0] = a[0] * b[0] + a[1] * b[2];
  result.m[0][1] = a[0] * b[1] + a[1] * b[3];
  result.m[1][0] = a[2] * b[0] + a[3] * b[2];
  result.m[1][1] = a[2] * b[1] + a[3] * b[3];
  result.error = 0;

  return result;
}
