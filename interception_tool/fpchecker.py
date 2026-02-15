#!/usr/bin/env python3

import subprocess
import sys
import os
import pathlib
from colors import *

#INTERCEPT_LIB = '/usr/workspace/wsa/laguna/fpchecker/FPChecker/interception_tool/intercept.so'
def _resolve_shared_library(lib_name: str) -> str:
  base_path = pathlib.Path(__file__).resolve().parent.parent
  candidates = [
      base_path / 'lib' / lib_name,
      base_path / 'lib64' / lib_name,
  ]
  for candidate in candidates:
    if candidate.exists():
      return str(candidate)
  return str(candidates[0])

INTERCEPT_LIB = _resolve_shared_library('libfpchecker_intercept_lib.so')

def runBuildCommand(params):
  prGreen('*** FPChecker ***')
  prGreen('Intercepting commands in: ' + ' '.join(params))
  params.insert(0, 'FPC_INSTRUMENT=1')
  params.insert(0,'LD_PRELOAD='+INTERCEPT_LIB)  

  try:
    cmd = ' '.join(params)
    print("Command: ", cmd)
    cmdOutput = subprocess.run(cmd, shell=True, check=True)
  except Exception as e:
    print(e)
    raise RuntimeError('Error when running fpchecker input')

if __name__ == '__main__':
  params = sys.argv
  params.pop(0)
  runBuildCommand(params)
