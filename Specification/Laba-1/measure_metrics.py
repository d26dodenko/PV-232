"""Измерения исходного модуля, отдельно от тестов и инструментария."""
from pathlib import Path
from statistics import median
import json
import platform
import timeit

from radon.complexity import cc_visit
from radon.raw import analyze

root = Path(__file__).parent
source = (root / 'calculator.py').read_text(encoding='utf-8')
raw = analyze(source)
timings = timeit.repeat('calculate(120, 3, "/")', setup='from calculator import calculate', number=10000, repeat=5)
metrics = {
    'scope': 'calculator.py only', 'python': platform.python_version(),
    'loc': raw.loc, 'sloc': raw.sloc, 'lloc': raw.lloc,
    'complexity': {item.name: item.complexity for item in cc_visit(source)},
    'latency_microseconds_median': median(timings) / 10000 * 1e6,
    'latency_method': '5 repeats of 10000 calls, median per call, excludes interpreter startup and UI',
}
(root / 'results').mkdir(exist_ok=True)
(root / 'results/metrics.json').write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(metrics, ensure_ascii=False, indent=2))
