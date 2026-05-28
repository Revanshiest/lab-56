from setuptools import setup, Extension

module = Extension(
    'cpython_wrapper',
    sources=['cpython_module.c', '../Function/matrix.c'],
    include_dirs=['../Function']
)

setup(
    name='cpython_wrapper',
    version='1.0',
    description='CPython API wrapper for matrix multiplication',
    ext_modules=[module]
)
