#!/usr/bin/env python3

import os
import subprocess
from colors import prCyan, prRed
from fpc_logging import logMessage, verbose

FORTRAN_WARNING = (
    "FPChecker detected a Fortran compiler command. "
    "The command is replayed natively without CPU instrumentation."
)


class Command:
  def __init__(self, compiler_name, params):
    self.compiler_name = compiler_name
    self.parameters = params

  def executeOriginalCommand(self):
    try:
      cmd = [self.compiler_name] + self.parameters
      if verbose():
        print('Executing original command:', ' '.join(cmd))
      subprocess.run(' '.join(cmd), shell=True, check=True)
    except subprocess.CalledProcessError as e:
      prRed(e)
      raise


if __name__ == '__main__':
  compiler_name = os.environ.get('FPC_COMPILER', 'gfortran')
  params = os.environ.get('FPC_COMPILER_PARAMS', '').split()

  if 'FPC_INSTRUMENT' in os.environ:
    logMessage(FORTRAN_WARNING)
    if verbose():
      prCyan(FORTRAN_WARNING)

  cmd = Command(compiler_name, params)
  cmd.executeOriginalCommand()
