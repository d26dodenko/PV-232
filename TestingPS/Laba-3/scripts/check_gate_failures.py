"""Фактически проверить отклонение ошибок тремя локальными quality gates."""
from pathlib import Path
import json
import os
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
os.chdir(root)
results = root / 'results/gate-demonstrations'
results.mkdir(parents=True, exist_ok=True)
scenarios = {
    'unit_failure': [sys.executable, '-m', 'pytest', 'demonstrations/failing_test.py', '-v', '--color=no'],
    'coverage_below_80': [sys.executable, '-m', 'pytest', 'tests/test_api.py::test_public_catalog',
                          '--cov=backend', '--cov-fail-under=80', '--cov-report=term-missing', '--color=no'],
    'high_severity_security': [sys.executable, '-m', 'bandit', 'demonstrations/insecure_fixture.py.txt', '-lll'],
}
summary = {}
for name, command in scenarios.items():
    completed = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='replace')
    (results / f'{name}.txt').write_text(completed.stdout + completed.stderr, encoding='utf-8')
    # Реальная локальная последовательность: build допускается только при exit_code=0.
    build_status = 'skipped' if completed.returncode != 0 else 'allowed'
    summary[name] = {'exit_code': completed.returncode, 'build': build_status}
    print(name, summary[name])
(results / 'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
if any(item['exit_code'] == 0 for item in summary.values()):
    raise SystemExit('Gate demonstration failed: an intentionally bad input was accepted')
