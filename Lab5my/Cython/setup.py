from setuptools import setup, Extension
from Cython.Build import cythonize

ext_modules = [
    Extension(
        "cython_impl",
        sources=["cython_module.pyx", "../Function/matrix.c"],
        include_dirs=["../Function"]
    )
]

setup(
    name="cython_impl",
    ext_modules=cythonize(ext_modules)
)
