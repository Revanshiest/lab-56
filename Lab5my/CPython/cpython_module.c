#define PY_SSIZE_T_CLEAN
#include "../Function/matrix.h"
#include <Python.h>

static PyObject *py_multiply_matrices(PyObject *self, PyObject *args) {
  PyObject *list_a, *list_b;

  if (!PyArg_ParseTuple(args, "O!O!", &PyList_Type, &list_a, &PyList_Type,
                        &list_b)) {
    return NULL;
  }

  if (PyList_Size(list_a) != 4 || PyList_Size(list_b) != 4) {
    PyErr_SetString(PyExc_ValueError, "Lists must contain exactly 4 elements.");
    return NULL;
  }

  double a[4], b[4];
  for (int i = 0; i < 4; i++) {
    PyObject *item_a = PyList_GetItem(list_a, i); // Borrowed reference
    PyObject *item_b = PyList_GetItem(list_b, i);

    if (!PyFloat_Check(item_a) && !PyLong_Check(item_a)) {
      PyErr_SetString(PyExc_TypeError, "List elements must be numbers.");
      return NULL;
    }
    if (!PyFloat_Check(item_b) && !PyLong_Check(item_b)) {
      PyErr_SetString(PyExc_TypeError, "List elements must be numbers.");
      return NULL;
    }

    a[i] = PyFloat_AsDouble(item_a);
    b[i] = PyFloat_AsDouble(item_b);
  }

  mat2x2 result = mat_mul(a, 4, b, 4);

  if (result.error) {
    PyErr_SetString(PyExc_RuntimeError, "C function returned an error.");
    return NULL;
  }

  PyObject *py_result = PyList_New(4);
  if (!py_result)
    return NULL;

  PyList_SetItem(py_result, 0, PyFloat_FromDouble(result.m[0][0]));
  PyList_SetItem(py_result, 1, PyFloat_FromDouble(result.m[0][1]));
  PyList_SetItem(py_result, 2, PyFloat_FromDouble(result.m[1][0]));
  PyList_SetItem(py_result, 3, PyFloat_FromDouble(result.m[1][1]));

  return py_result;
}

static PyMethodDef CPythonMethods[] = {{"multiply_matrices",
                                        py_multiply_matrices, METH_VARARGS,
                                        "Multiply two 2x2 matrices."},
                                       {NULL, NULL, 0, NULL}};

static struct PyModuleDef cpythonmodule = {
    PyModuleDef_HEAD_INIT, "cpython_wrapper", NULL, -1, CPythonMethods};

PyMODINIT_FUNC PyInit_cpython_wrapper(void) {
  return PyModule_Create(&cpythonmodule);
}
