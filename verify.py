"""Run all certificates with Python 3.9+ and a C++17 compiler. No extra packages."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

def run(*args):
    subprocess.run(args, cwd=here, check=True)

if __name__ == '__main__':
    here=Path(__file__).resolve().parent
    for name in ('conditional.py','conditional_extension.py','one.py','two.py'):
        print(name,flush=True)
        run(sys.executable, '-I', name)
    print('zero.cpp',flush=True)
    with TemporaryDirectory() as temp:
        exe=Path(temp).resolve()/('zero.exe' if os.name=='nt' else 'zero')
        run(os.environ.get('CXX','c++'),'-std=c++17','-O3','zero.cpp','-o',str(exe))
        run(str(exe))
    print('global_bound.py',flush=True)
    run(sys.executable,'-I','global_bound.py')
    print('All checks passed.')
