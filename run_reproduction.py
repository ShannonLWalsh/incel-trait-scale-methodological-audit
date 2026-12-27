"""Regenerate all aggregate outputs and figures, then run numerical and asset checks."""
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parent
def run(script, capture=False):
    return subprocess.run([sys.executable,str(ROOT/script)],cwd=ROOT,check=True,
                          capture_output=capture,text=True,encoding='utf-8')
if __name__=='__main__':
    result=run('verify.py',capture=True)
    (ROOT/'verification.txt').write_text(result.stdout,encoding='utf-8')
    run('make_figures.py')
    run('test_package.py')
    print('Reproduction completed successfully.')
