#!/bin/bash

export FPC_COMPILER="${FPC_ORIG_COMPILER:-gfortran}"
export FPC_COMPILER_PARAMS=`printf "%q " "$@"`
DIR=`dirname $0`
exec "$DIR/../cpu_checking/fortran_fpchecker.py"
