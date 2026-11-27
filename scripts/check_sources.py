#!/usr/bin/env python3
"""Check public source availability/content drift; never assert policy verification."""
import concurrent.futures
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'data/us_ca_carrier_unlock_policies.json').read_text())
STATE = ROOT / '.source-state' / 'latest.json'
previous = json.loads(STATE.read_text()) if STATE.exists() else {}
old = {r['name']: r for r in previous.get('results', [])}

def check(item):
    name, url = item
    result = {'name': name, 'url': url, 'policy_verified': False}
    try:
        req = Request(url, headers={'User-Agent': 'NorthAmericaGSM-SourceCheck/1.0 (source availability review)'})
        with urlopen(req, timeout=20) as response:
            content = response.read(5_000_001)
            result['http_status'] = response.status
            result['final_url'] = response.url
        if len(content) > 5_000_000:
            raise ValueError('Source exceeds 5 MB limit')
        digest = hashlib.sha256(content).hexdigest()
        result['sha256'] = digest
        prior = old.get(name, {}).get('sha256')
        result['status'] = 'baseline' if not prior else ('unchanged_bytes' if digest == prior else 'changed_review_needed')
        # A successful HTTP response can still be a challenge/loading page.
        lowered = content.lower()
        if any(marker in lowered for marker in [b'captcha', b'access denied', b'just a moment', b'incapsula']):
            result['status'] = 'possible_challenge_review_needed'
        result['note'] = 'HTTP/hash check only; dynamic HTML changes may be noise. Human semantic review required.'
    except Exception as error:
        result['status'] = 'fetch_failed_review_needed'
        result['error'] = str(error)[:300]
    return result

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(check, DATA['sources'].items()))
report = {'checked_at': datetime.now(timezone.utc).isoformat(), 'last_policy_review_unchanged': DATA['source_review_date'], 'results': results}
STATE.parent.mkdir(exist_ok=True)
STATE.write_text(json.dumps(report, indent=2) + '\n')
summary = ['# Source availability heartbeat', '', 'This run does not verify policy meaning or change published review dates.', '', '| Source | Result |', '| --- | --- |']
summary += ['| ' + r['name'] + ' | ' + r['status'] + ' |' for r in results]
if os.environ.get('GITHUB_STEP_SUMMARY'):
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as stream:
        stream.write('\n'.join(summary) + '\n')
print('\n'.join(summary))
