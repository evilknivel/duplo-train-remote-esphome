"""Builds all modified parts from the original STL files.

1. Put the original files into cad/originals/ (see cad/README.md for the exact names).
2. pip install -r cad/requirements.txt
3. python cad/scripts/build_all.py
Output goes to stl/.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
ORIG = os.path.join(ROOT, 'cad', 'originals')
OUT = os.path.join(ROOT, 'stl')

ORIGINALS = {
    'body':            'RLDT - Body v1.0.stl',
    'topplate':        'RLDT - TopPlate v1.0.stl',
    'throttle_holder': 'RLDT - Throttle Stick Holder v1.0.stl',
    'button_holder':   'RLDT - Button Holder v1.0.stl',
}


def run(script, *args):
    print(f'\n=== {script} ===')
    subprocess.run([sys.executable, os.path.join(HERE, script), *args], check=True, cwd=HERE)


def o(key): return os.path.join(ORIG, ORIGINALS[key])


for sub in ('body', 'topplate', 'throttle-holder', 'button-holder', 'buttons', 'retrofit'):
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)

run('body.py', o('body'), os.path.join(OUT, 'body', 'body.stl'))
run('body_devkitc6.py', os.path.join(OUT, 'body', 'body.stl'), os.path.join(OUT, 'body', 'body_devkitc6.stl'),
    os.path.join(OUT, 'body', 'holder_test_devkitc6.stl'))
run('topplate.py', o('topplate'), os.path.join(OUT, 'topplate'))
run('throttle_holder.py', o('throttle_holder'), os.path.join(OUT, 'throttle-holder', 'throttle_holder.stl'))
run('button_holder.py', o('button_holder'), os.path.join(OUT, 'button-holder', 'button_holder.stl'))
run('buttons.py', ORIG, os.path.join(OUT, 'buttons'))
run('brace.py', os.path.join(OUT, 'retrofit'))
print('\nDone.')
