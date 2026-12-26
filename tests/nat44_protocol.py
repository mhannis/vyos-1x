#!/usr/bin/env python3
"""Exercise the installed VyOS validator against disposable VPP interfaces."""
import importlib.util
from pathlib import Path
import sys


def mapping(protocol, port=8443, target='192.0.2.2'):
    return dict(protocol=protocol,
                local=dict(address=target, port='9080'),
                external=dict(address='198.51.100.1', port=str(port)))


def config(*rules):
    return dict(interface=dict(inside=['host-lan'], outside=['host-wan']),
                static=dict(rule=dict(enumerate(rules, 1))),
                changed_static_rules=list(range(1, len(rules) + 1)),
                changed_exclude_rules=[])


tcp = mapping('tcp')
udp = mapping('udp')
full = dict(protocol='all', local=dict(address='192.0.2.3'),
            external=dict(address='198.51.100.1'))
cases = [
    ('tcp', (tcp,), True), ('udp', (udp,), True),
    ('distinct', (tcp, mapping('tcp', 8444)), True),
    ('tcp-udp', (tcp, udp), True), ('udp-tcp', (udp, tcp), True),
    ('tcp-duplicate', (tcp, tcp), False), ('udp-duplicate', (udp, udp), False),
    ('other-target', (tcp, mapping('tcp', target='192.0.2.3')), False),
    ('all-first', (full, udp), False), ('all-last', (tcp, full), False),
    ('all-duplicate', (full, full), False),
    ('same-numeric-port', (tcp, mapping('tcp', '08443')), False),
]


def load(path):
    spec = importlib.util.spec_from_file_location('nat44_test_target', path)
    target = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(target)
    return target


if __name__ == '__main__':
    target = load(Path(sys.argv[1]))
    failed = []
    for name, rules, expected in cases:
        try:
            target.verify(config(*rules))
            result = True
        except target.ConfigError as exc:
            if 'already in use' not in ' '.join(str(exc).split()):
                raise
            result = False
        if result != expected:
            failed.append(name)
    if failed:
        raise SystemExit('Mismatch: ' + ', '.join(failed))
    print(len(cases), 'NAT44 validation cases passed')
