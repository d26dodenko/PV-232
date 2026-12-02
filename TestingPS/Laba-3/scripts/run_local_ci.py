"""Локальная последовательность gates без обращений к GitHub.

Запуск: python scripts/run_local_ci.py [--demonstration MODE]
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument('--demonstration', choices=['normal', 'unit-failure', 'low-coverage', 'security-failure'], default='normal')
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
os.chdir(root)
output = root / 'results/local-ci' / args.demonstration
output.mkdir(parents=True, exist_ok=True)
npm = shutil.which('npm.cmd') or shutil.which('npm')
python = sys.executable
env = dict(os.environ, LAB_PYTHON=python, PYTHONIOENCODING='utf-8', NO_COLOR='1')

commands = [
    ('lint', [npm, 'run', 'lint']),
    ('unit', [python, '-m', 'pytest', 'tests/test_domain.py', '-v', '--cov=backend.domain', '--cov-branch',
              '--cov-fail-under=80', '--cov-report=term-missing', '--cov-report=html:results/local-ci/normal/coverage',
              '--junitxml=results/local-ci/normal/unit.xml', '--color=no']),
    ('security', [python, '-m', 'bandit', '-r', 'backend', '-lll', '-f', 'json', '-o', 'results/local-ci/normal/bandit.json']),
    ('build', [npm, 'run', 'build']),
    ('integration', [python, '-m', 'pytest', 'tests/test_api.py', '-v', '--junitxml=results/local-ci/normal/integration.xml', '--color=no']),
    ('e2e', [npm, 'run', 'test:e2e']),
]
if args.demonstration == 'unit-failure':
    commands[1] = ('unit', [python, '-m', 'pytest', 'demonstrations/failing_test.py', '-v', '--color=no'])
elif args.demonstration == 'low-coverage':
    commands[1] = ('unit', [python, '-m', 'pytest', 'tests/test_api.py::test_public_catalog', '--cov=backend',
                           '--cov-fail-under=80', '--cov-report=term-missing', '--color=no'])
elif args.demonstration == 'security-failure':
    commands[2] = ('security', [python, '-m', 'bandit', 'demonstrations/insecure_fixture.py.txt', '-lll'])

summary = {'mode': args.demonstration, 'location': 'local only; not GitHub Actions', 'stages': []}
blocked = False
for name, command in commands:
    if blocked:
        summary['stages'].append({'name': name, 'status': 'skipped'})
        continue
    completed = subprocess.run(command, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    (output / (name + '.txt')).write_text(completed.stdout + completed.stderr, encoding='utf-8')
    status = 'passed' if completed.returncode == 0 else 'failed'
    summary['stages'].append({'name': name, 'status': status, 'exit_code': completed.returncode})
    print(name + ': ' + status, flush=True)
    blocked = completed.returncode != 0
summary['release_gate'] = 'skipped' if blocked else 'passed; no deployment performed'
(output / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
raise SystemExit(1 if blocked else 0)
