import sys
import os
import time
import statistics
import random

import matplotlib.pyplot as plt
import numpy as np

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

NUM_SAMPLES = 100000
NUM_MEASUREMENTS = 50

def generate_test_data():
    data = []
    for i in range(NUM_SAMPLES):
        a = [random.uniform(-100, 100) for _ in range(4)]
        b = [random.uniform(-100, 100) for _ in range(4)]
        data.append((a, b))
    return data

def run_measurements(test_func, name, test_data):
    # warmup
    for a, b in test_data[:1000]:
        test_func(a, b)

    measurements = []
    for i in range(NUM_MEASUREMENTS):
        start = time.perf_counter()
        for a, b in test_data:
            result = test_func(a, b)
        elapsed = time.perf_counter() - start
        measurements.append(elapsed)
        print(f"{name} | Run {i + 1:02d}: {elapsed:.4f}s")

    return {
        "name": name,
        "measurements": measurements,
        "min": min(measurements),
        "max": max(measurements),
        "mean": statistics.mean(measurements),
        "median": statistics.median(measurements),
        "std": statistics.stdev(measurements),
    }

def test_ctypes(test_data):
    try:
        sys.path.insert(0, os.path.join(SCRIPT_DIR, "CTypes"))
        import ctypes_impl
        return run_measurements(ctypes_impl.multiply_matrices, "ctypes", test_data)
    except Exception as e:
        print("ctypes error:", e)
        return None

def test_cffi(test_data):
    try:
        sys.path.insert(0, os.path.join(SCRIPT_DIR, "CFFI"))
        import cffi_impl
        return run_measurements(cffi_impl.multiply_matrices, "cffi", test_data)
    except Exception as e:
        print("cffi error:", e)
        return None

def test_cpython(test_data):
    try:
        sys.path.insert(0, os.path.join(SCRIPT_DIR, "CPython"))
        import cpython_wrapper
        return run_measurements(cpython_wrapper.multiply_matrices, "CPython API", test_data)
    except Exception as e:
        print("CPython error:", e)
        return None

def test_cython(test_data):
    try:
        sys.path.insert(0, os.path.join(SCRIPT_DIR, "Cython"))
        import cython_impl
        return run_measurements(cython_impl.multiply_matrices, "Cython", test_data)
    except Exception as e:
        print("Cython error:", e)
        return None

def print_summary(results):
    successful = [r for r in results if r is not None]
    if not successful:
        print("No successful benchmarks.")
        return

    print("\n")
    print(f"{'Implementation':<20}{'Min':<12}{'Max':<12}{'Mean':<12}{'Median':<12}{'Std':<12}")
    print("-" * 80)
    for r in successful:
        print(f"{r['name']:<20}{r['min']:<12.4f}{r['max']:<12.4f}{r['mean']:<12.4f}{r['median']:<12.4f}{r['std']:<12.4f}")

    fastest = min(successful, key=lambda x: x["mean"])
    print("\nFastest:", fastest["name"])

def create_chart(results):
    successful = [r for r in results if r is not None]
    if not successful:
        return

    names = [r["name"] for r in successful]
    means = [r["mean"] for r in successful]
    stds = [r["std"] for r in successful]

    fig, ax = plt.subplots(figsize=(10, 6))
    x = np.arange(len(names))
    ax.bar(x, means, yerr=stds, capsize=5, color=['#4C72B0', '#DD8452', '#55A868', '#C44E52'][:len(names)])
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.set_ylabel("Time (seconds)")
    ax.set_title("FFI Benchmark: 2x2 Matrix Multiplication")
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    
    chart_path = os.path.join(SCRIPT_DIR, "benchmark_chart.png")
    plt.savefig(chart_path)
    print(f"\nChart saved to {chart_path}")

if __name__ == "__main__":
    print("Generating test data...")
    test_data = generate_test_data()
    print(f"Generated {len(test_data)} sample pairs.\n")
    
    results = []
    results.append(test_ctypes(test_data))
    results.append(test_cffi(test_data))
    results.append(test_cpython(test_data))
    results.append(test_cython(test_data))
    
    print_summary(results)
    create_chart(results)
