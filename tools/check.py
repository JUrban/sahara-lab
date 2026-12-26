"""Run local checks on the checked-in edition. Optional browser check is separate."""
import os
import subprocess
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    env=dict(os.environ,PYTHON=sys.executable,PYTHONUTF8='1')
    for test in sorted((ROOT/'tests').glob('*.py')):
        if test.name!='browser.py':
            print('Checking',test.name,flush=True)
            subprocess.run([sys.executable,str(test)],cwd=ROOT,env=env,check=True)
    for test in sorted((ROOT/'tests').glob('*.cjs')):
        if test.name not in {'explorer.cjs','studies.cjs','replay.cjs'}:
            subprocess.run(['node',str(test)],cwd=ROOT,env=env,check=True)
    print('All offline checks passed.')
if __name__=='__main__': main()
