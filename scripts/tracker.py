#!/usr/bin/env python3
"""Application tracker: one CSV per user, with follow-up reminders.

Usage:
  tracker.py FILE seen --url URL | --company C --title T     exit 0 if already tracked (prints row), 1 if new
  tracker.py FILE add --company C --title T --url URL [--location L] [--source S] [--status found] [--notes N]
  tracker.py FILE update --id ID [--status S] [--notes N] [--follow-up YYYY-MM-DD] [--next-action TEXT]
  tracker.py FILE due [--date YYYY-MM-DD]                     rows whose follow-up date is today or earlier
  tracker.py FILE list [--status S]

Statuses: found, skipped, drafted, ready, applied, interviewing, offer, rejected, withdrawn.
Setting status=applied sets applied_date to today and a follow-up 7 days out (unless given).
Setting status=interviewing sets next_action to "interview prep" if empty.
"""
import argparse, csv, datetime as dt, os, sys

COLS = ['id', 'date_added', 'company', 'title', 'location', 'url', 'source', 'status',
        'applied_date', 'follow_up_date', 'next_action', 'notes']
STATUSES = {'found', 'skipped', 'drafted', 'ready', 'applied', 'interviewing', 'offer', 'rejected', 'withdrawn'}
CLOSED = {'skipped', 'offer', 'rejected', 'withdrawn'}
today = dt.date.today()


def load(f):
    if not os.path.exists(f):
        return []
    with open(f, newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def save(f, rows):
    os.makedirs(os.path.dirname(os.path.abspath(f)), exist_ok=True)
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, '') for k in COLS})


def norm(s):
    return ' '.join((s or '').lower().split())


def show(rows):
    for r in rows:
        print(' | '.join(f'{k}={r[k]}' for k in COLS if r.get(k)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('cmd', choices=['seen', 'add', 'update', 'due', 'list'])
    for k in ['url', 'company', 'title', 'location', 'source', 'status', 'notes', 'id', 'follow-up', 'next-action', 'date']:
        ap.add_argument('--' + k)
    a = ap.parse_args()
    rows = load(a.file)

    if a.status and a.status not in STATUSES:
        sys.exit(f'unknown status {a.status}; use one of {sorted(STATUSES)}')

    if a.cmd == 'seen':
        hit = [r for r in rows if (a.url and norm(r['url']) == norm(a.url)) or
               (a.company and a.title and norm(r['company']) == norm(a.company) and norm(r['title']) == norm(a.title))]
        show(hit)
        sys.exit(0 if hit else 1)

    if a.cmd == 'add':
        if not (a.company and a.title):
            sys.exit('add needs --company and --title')
        nid = str(max([int(r['id']) for r in rows if r['id'].isdigit()] or [0]) + 1)
        rows.append({'id': nid, 'date_added': today.isoformat(), 'company': a.company, 'title': a.title,
                     'location': a.location or '', 'url': a.url or '', 'source': a.source or '',
                     'status': a.status or 'found', 'notes': a.notes or ''})
        save(a.file, rows); print(f'added id={nid}')
        return

    if a.cmd == 'update':
        r = next((r for r in rows if r['id'] == a.id), None)
        if not r:
            sys.exit(f'no row with id {a.id}')
        if a.status:
            r['status'] = a.status
            if a.status == 'applied':
                r['applied_date'] = r.get('applied_date') or today.isoformat()
                r['follow_up_date'] = a.follow_up or (today + dt.timedelta(days=7)).isoformat()
                r['next_action'] = a.next_action or 'follow up with recruiter if no reply'
            if a.status == 'interviewing' and not (a.next_action or r.get('next_action')):
                r['next_action'] = 'interview prep'
            if a.status in CLOSED:
                r['follow_up_date'] = ''; r['next_action'] = ''
        if a.follow_up: r['follow_up_date'] = a.follow_up
        if a.next_action: r['next_action'] = a.next_action
        if a.notes: r['notes'] = (r.get('notes', '') + ' ; ' if r.get('notes') else '') + a.notes
        save(a.file, rows); show([r])
        return

    if a.cmd == 'due':
        d = dt.date.fromisoformat(a.date) if a.date else today
        show([r for r in rows if r.get('follow_up_date') and r['status'] not in CLOSED
              and dt.date.fromisoformat(r['follow_up_date']) <= d])
        return

    if a.cmd == 'list':
        show([r for r in rows if not a.status or r['status'] == a.status])


if __name__ == '__main__':
    main()
