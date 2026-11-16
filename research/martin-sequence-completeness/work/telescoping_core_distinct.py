"""One bounded exact auxiliary-core test at all permutations of (3,2,1).

uv run --with networkx --with pynauty <this-file>
Only K31,3 and K35,1 are evaluated, alternating sides per parameter triple.
The existing Martin recurrence is used with one shared, strictly capped cache.
"""

import gzip
import hashlib
from itertools import permutations
import json
from pathlib import Path
import signal
import time

from exceptional_pair import first_reduction, load_graphs
from symmetrized_core import Martin, specialized_matrix


WORK = Path(__file__).resolve().parent
OUTPUT = WORK / 'telescoping-core-distinct.json'
CACHE_OUTPUT = WORK / 'telescoping-core-distinct-cache.json.gz'
STATE_LIMIT = 200000
SECONDS = 120


class ProbeLimit(RuntimeError):
    pass


class LimitedCache(dict):
    def __setitem__(self, key, value):
        if key not in self and len(self) >= STATE_LIMIT:
            raise ProbeLimit('exact 200000 cached-state limit')
        super().__setitem__(key, value)


def alarm_handler(signum, frame):
    raise ProbeLimit('120-second wall-clock computation limit')


def comparison(report):
    left = {tuple(row['parameter']): row['left_value'] for row in report['case'] if 'left_value' in row}
    right = {tuple(row['parameter']): row['right_value'] for row in report['case'] if 'right_value' in row}
    report['completed_side_counts'] = {'left': len(left), 'right': len(right)}
    report['fixed_parameter_frame'] = []
    for frame in permutations(range(3)):
        rows = []
        for abc in report['parameter_order']:
            abc = tuple(abc)
            rhs = tuple(abc[j] for j in frame)
            if abc in left and rhs in right:
                rows.append({'left_parameter': abc, 'right_parameter': rhs,
                             'difference': left[abc] - right[rhs]})
        complete = len(rows) == 6
        failed = any(row['difference'] for row in rows)
        report['fixed_parameter_frame'].append({
            'frame': frame, 'comparison': rows, 'complete': complete,
            'status': 'rejected_by_completed_comparison' if failed else (
                'equal_on_all_six_test_points' if complete else 'undetermined'),
        })
    report['S3_sum'] = {
        'permutation_multiplicity': 1,
        'complete': len(left) == len(right) == 6,
        'left_completed_sum': sum(left.values()),
        'right_completed_sum': sum(right.values()),
    }
    if report['S3_sum']['complete']:
        difference = sum(left.values()) - sum(right.values())
        report['S3_sum'].update({'difference': difference, 'equal': difference == 0})
    return report


def save(report):
    OUTPUT.write_text(json.dumps(comparison(report), indent=2) + '\n')


def main():
    protected = [WORK / 'telescoping_core_probe.py', WORK / 'telescoping-core-probe.json']
    protected_hash = {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in protected}
    graphs = load_graphs()
    cores = {'left': first_reduction(graphs[31], 3), 'right': first_reduction(graphs[35], 1)}
    parameter = list(permutations((3, 2, 1)))
    martin = Martin(degree=24, state_limit=STATE_LIMIT, seconds=SECONDS)
    martin.cache = LimitedCache()
    report = {
        'purpose': 'Fully distinct auxiliary weighted-core discrimination; not an original Martin-sequence prefix',
        'pair': [31, 35], 'removed': [3, 1], 'triple': [3, 2, 1], 'regular_degree': 24,
        'parameter_order': parameter, 'evaluation_order': 'left then right for each triple',
        'shared_cache': True, 'state_limit': STATE_LIMIT, 'runtime_limit_seconds': SECONDS,
        'complete': False, 'case': [], 'protected_previous_record': protected_hash,
        'implementation_sha256': hashlib.sha256((WORK / 'symmetrized_core.py').read_bytes()).hexdigest(),
    }
    signal.signal(signal.SIGALRM, alarm_handler)
    signal.setitimer(signal.ITIMER_REAL, max(0.001, martin.deadline - time.monotonic()))
    current = None
    try:
        for abc in parameter:
            row = {'parameter': abc}
            report['case'].append(row)
            for side in ('left', 'right'):
                current = {'parameter': abc, 'side': side, 'case_index': len(report['case']) - 1}
                report['active_evaluation'] = current
                value = martin(specialized_matrix(cores[side], abc))
                row[f'{side}_value'] = value
                row[f'{side}_completed_seconds'] = time.monotonic() - martin.start
                row[f'{side}_cached_states'] = len(martin.cache)
                print(json.dumps({'parameter': abc, 'side': side, 'value': value,
                                  'cached_states': len(martin.cache),
                                  'seconds': row[f'{side}_completed_seconds']}), flush=True)
                if side == 'right':
                    row['difference'] = row['left_value'] - row['right_value']
                    row['equal'] = row['difference'] == 0
                report['cached_states'] = len(martin.cache)
                report['calls'] = martin.calls
                save(report)
        report['complete'] = True
        report['stop'] = 'all_twelve_evaluations_complete'
        report['active_evaluation'] = None
    except RuntimeError as error:
        report['stop'] = 'budget_limit'
        report['limit'] = str(error)
        report['active_evaluation'] = current
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    report['computation_seconds'] = time.monotonic() - martin.start
    report['cached_states'] = len(martin.cache)
    report['calls'] = martin.calls
    report['factor_cut_count'] = martin.factor_cut_count
    assert len(martin.cache) <= STATE_LIMIT
    if not report['complete']:
        # Completed subproblem values are exact even when the active root call
        # is interrupted. Keys can be reconstructed from colors and cert_hex.
        with gzip.open(CACHE_OUTPUT, 'wt') as stream:
            json.dump({'degree': 24, 'state_count': len(martin.cache), 'entry': [
                {'colors': colors, 'certificate_hex': certificate.hex(), 'value': value}
                for (colors, certificate), value in martin.cache.items()
            ]}, stream, separators=(',', ':'))
        report['retained_cache'] = {'file': CACHE_OUTPUT.name,
                                  'sha256': hashlib.sha256(CACHE_OUTPUT.read_bytes()).hexdigest()}
    for path in protected:
        assert hashlib.sha256(path.read_bytes()).hexdigest() == protected_hash[path.name]
    save(report)
    print(json.dumps({key: value for key, value in report.items()
                      if key not in ('case', 'fixed_parameter_frame')}, indent=2), flush=True)


if __name__ == '__main__':
    main()
