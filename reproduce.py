"""Reproduce the public demonstrations offline with Python 3.9+."""
import csv
from collections import Counter
from datetime import date, datetime, timedelta
from fractions import Fraction
from pathlib import Path

ANCHOR = date(2012, 12, 21)
END = date(2100, 1, 1)


def position(day):
    return 1 + ((day - ANCHOR).days + 159) % 260


def read_events():
    events = {}
    ids = {'solar': set(), 'lunar': set()}
    with Path(__file__).with_name('eclipses.csv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f):
            td = datetime.fromisoformat(row['greatest_td'])
            day = (td - timedelta(seconds=int(row['delta_t_seconds']))).date()
            assert day.isoformat() == row['date_ut']
            assert date(1900, 1, 1) <= day < END and day not in events
            events[day] = row['type']
            ids[row['type']].add(int(row['catalog_id']))
    assert ids['solar'] == set(range(9281, 9733))
    assert ids['lunar'] == set(range(9420, 9877))
    return events


def returns(events, rounds):
    counts = Counter()
    for day, kind in events.items():
        target = day + timedelta(days=260 * rounds)
        if target >= END:
            continue
        other = events.get(target)
        counts['miss' if other is None else 'same' if other == kind else 'switch'] += 1
    return counts


def search_demo():
    # A uniform hidden position. Each guess has the same marginal probability.
    wheel = range(260)
    for guesses in ([0], [0] * 258, list(range(258))):
        hits = [guesses.count(x) for x in wheel]
        mean = Fraction(sum(hits), 260)
        any_hit = Fraction(sum(h > 0 for h in hits), 260)
        assert any_hit == Fraction(len(set(guesses)), 260)
        print(len(guesses), 'guesses,', len(set(guesses)), 'distinct,',
              'expected hits', mean, 'P(any hit)', any_hit)
    # A residue fixes the two coarser labels, so the joint event is unchanged.
    labels = [(i % 13, (i % 13) % 4, min(i % 13, 12 - i % 13)) for i in wheel]
    joint = Fraction(labels.count(labels[0]), 260)
    assert joint == Fraction(1, 13)
    print('Three dependent labels match:', joint)


def main():
    search_demo()
    events = read_events()
    assert Counter(events.values()) == {'solar': 452, 'lunar': 457}
    occupied = {position(d) for d in events}
    pairs = [k for k in range(1, 131) if {k, k + 130} <= occupied]
    assert len(occupied) == 124 and not pairs
    print(len(events), 'events,', len(occupied), 'positions,', len(pairs), 'opposite pairs')
    for rounds, expected in [(18, {'switch': 322, 'miss': 527}),
                             (46, {'same': 588, 'miss': 170})]:
        counts = returns(events, rounds)
        assert counts == expected
        print(rounds, 'rounds,', sum(counts.values()), 'eligible:', dict(counts))


if __name__ == '__main__':
    main()
