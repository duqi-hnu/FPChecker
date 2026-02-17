#!/usr/bin/env python

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
TRACING_TOOL_PATH = REPO_ROOT / "tracing_tool"
CPU_CHECKING_PATH = REPO_ROOT / "cpu_checking"
if str(TRACING_TOOL_PATH) not in sys.path:
    sys.path.insert(0, str(TRACING_TOOL_PATH))
if str(CPU_CHECKING_PATH) not in sys.path:
    sys.path.insert(0, str(CPU_CHECKING_PATH))

import clang_fpchecker
import fpchecker as tracing_fpchecker
import strace_module


def test_supported_fortran_compilers_detected():
    tracer = strace_module.CommandsTracing(["make"])
    assert tracer.isASupportedCompiler("/usr/bin/gfortran")
    assert tracer.isASupportedCompiler("/usr/bin/mpifort")
    assert tracer.isASupportedCompiler("/opt/llvm/bin/flang-new")
    assert tracer.isASupportedCompiler("/usr/bin/ifx")
    assert tracer.isASupportedCompiler("/usr/bin/nvfortran")


def test_shell_top_command_detects_fortran_compiler():
    tracer = strace_module.CommandsTracing(["make"])
    line = (
        'execve("/bin/sh", ["/bin/sh", "-c", '
        '"/usr/bin/mpifort -c src/compute.f90 -o compute.o"], '
        "0x7fffffffb780 /* 128 vars */) = 0"
    )
    detected = tracer.isTopCommand(line)
    assert detected is not None
    assert "mpifort" in detected


def test_fortran_file_extensions_are_detected():
    assert (
        tracing_fpchecker.CompilationCommand.getCodeFileName(
            "mpifort -c src/compute.f90 -o compute.o"
        )
        == "src/compute.f90"
    )
    assert (
        tracing_fpchecker.CompilationCommand.getCodeFileName(
            "gfortran -c src/model.F08 -o model.o"
        )
        == "src/model.F08"
    )


def test_cpu_wrapper_resolves_library_from_portable_libdirs():
    assert (
        clang_fpchecker.FPCHECKER_LIB.endswith("libfpchecker_cpu.so")
        or clang_fpchecker.FPCHECKER_LIB.endswith("libfpchecker_cpu.dylib")
    )
