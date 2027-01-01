#!/usr/bin/env python3
"""Makes the four tables from sources/passages.tsv and tests the numbers of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit or a word has changed
  python3 build/count.py --check train=FILE respond=FILE ...   also looks up each passage in the text of a page that you saved yourself
Python 3, standard library only. The keys are in sources.tsv."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = {r['id']: r for r in tsv('sources/passages')}
def words(i): return PAS[i]['exact_words']
def num(i, unit, which=0): return int(re.findall(rf'(\d+) {unit}', words(i))[which])
def years(): return num('rate_store', 'years')
def days(): return num('claim_notice', 'days')
def build():
    r = lambda *c: [str(x) for x in c]; w = lambda i: [words(i), SRC[PAS[i]['source_key']]['address']]; T = {}
    T['1_what_one_rating_does'] = [r('question', 'answer', 'exact_words', 'address'),
        r('What is stored', 'the entire related conversation', *w('rate_store')),
        r('For how long, at most, in years', years(), *w('rate_store')),
        r('Is it cut loose from the account', 'yes, before Anthropic uses it', *w('rate_delink')),
        r('Is it joined with other chats', 'no', *w('rate_others')),
        r('What it may be used for', 'analysis, research, study of user behavior, training', *w('rate_uses')),
        r('What the terms say on use', 'however Anthropic chooses', *w('terms_choose')),
        r('Does the training switch cover it', 'no, feedback is an exception', *w('terms_optout')),
        r('Does Anthropic filter sensitive data', 'it says so, in its announcement on training and retention', *w('filter')),
        r('Is anything left out', 'raw content from connectors', *w('rate_connectors')),
        r('Is it the same on a Team or Enterprise account', 'yes, the same five years', *w('work_rate')),
        r('What Google says on feedback for Gemini, at most, in years', num('google_feedback', 'years'), *w('google_feedback'))]
    T['2_how_long_a_chat_is_kept'] = [r('chat', 'at_most', 'unit', 'exact_words', 'address'),
        r('deleted by you', num('keep_deleted', 'days'), 'days', *w('keep_deleted')),
        r('training switch on', num('keep_training', 'years'), 'years', *w('keep_training')),
        r('flagged by the safety system', num('keep_flagged', 'years'), 'years', *w('keep_flagged')),
        r('rated by you', years(), 'years', *w('rate_store'))]
    T['3_when_an_employer_claims_the_account'] = [r('step', 'what_happens', 'exact_words', 'address'),
        r('Who can claim', 'an employer with the Enterprise plan, not one with the Team plan', *w('claim_who')),
        r('Notice', f'email and banner, deadline at least {days()} days from the start of the claim', *w('claim_notice')),
        r('You choose "Bring what you can"', 'most chats move', *w('claim_most')),
        r('And the personal account then', 'closes, and what did not move will be deleted', *w('claim_bring_closes')),
        r('The choice of chats', 'not possible', *w('claim_pick')),
        r('What the employer can access then', 'what moves', *w('claim_see')),
        r('Undo', 'not possible', *w('claim_undo')),
        r('You choose "Start fresh"', 'nothing moves, the account closes', *w('claim_fresh')),
        r('You choose nothing', 'the account closes', *w('claim_silent')),
        r('An account on a private address', 'not affected', *w('claim_private'))]
    T['4_what_to_do'] = [r('step', 'exact_words', 'address'),
        r("Don't rate a private chat", *w('terms_feedback')),
        r('Settings, Privacy, "Help Improve our AI models": off', *w('do_switch')),
        r('On a work address: export your chats under Settings, Privacy', *w('do_export')),
        r('The export works on the web and in the desktop app, not in the phone apps', *w('do_export_where')),
        r('Keep private chats in an account on a private address', *w('claim_private')),
        r('The address of an account cannot be changed, so that takes a new account', *w('do_address'))]
    return {k: '\n'.join('\t'.join(x) for x in v) + '\n' for k, v in T.items()}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for k, v in build().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok(f'table {k}', f.read() == v, True)
    ok('years, consumer accounts', years(), 5); ok('years, work accounts', num('work_rate', 'years'), 5); ok('years, retention page', num('keep_feedback', 'years'), 5)
    ok('days of notice, at least', days(), 30); ok('days after you delete', num('keep_deleted', 'days'), 30)
    ok('years, training switch on', num('keep_training', 'years'), 5); ok('years, flagged chats', num('keep_flagged', 'years'), 2); ok('years, flagged scores', num('keep_flagged', 'years', 1), 7)
    ok('the whole conversation', 'the entire related conversation, including any content' in words('rate_store'), True)
    ok('the terms', 'however we choose' in words('terms_choose'), True); ok('what moves', 'Your organization can access what moves' in words('claim_see'), True)
    ok('years, Google on Gemini feedback', num('google_feedback', 'years'), 3)
    ok('passages', len(PAS), 33); ok('sources', len(SRC), 12)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for i, q in PAS.items():
            if q['source_key'] == k: ok(f'{k}: passage {i} is in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for k, v in build().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
