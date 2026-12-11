"""Groq error handling. Never store provider messages or API keys."""
import math
import re
import time
from email.utils import parsedate_to_datetime

def retry_seconds(error, attempt=0, now=None):
    headers = getattr(getattr(error, 'response', None), 'headers', {})
    raw = headers.get('retry-after') or headers.get('Retry-After')
    if raw:
        try:
            return max(1, math.ceil(float(raw)))
        except (ValueError, OverflowError):
            try:
                return max(1, math.ceil(parsedate_to_datetime(raw).timestamp() -
                                       (time.time() if now is None else now)))
            except (ValueError, TypeError, OverflowError):
                pass
    match = re.search(r'try again in\s+((?:[\d.]+\s*(?:ms|[dhms])\s*)+)', str(error), re.I)
    if match:
        units = {'d':86400, 'h':3600, 'm':60, 's':1, 'ms':.001}
        parts = re.findall(r'(\d+(?:\.\d+)?)\s*(ms|[dhms])', match[1].lower())
        if parts:
            return max(1, math.ceil(sum(float(v)*units[u] for v,u in parts)))
    return min(600, 60 * 2**min(attempt,4))

def describe(error):
    code = getattr(error, 'status_code', None)
    name = type(error).__name__
    if code == 429 or name == 'RateLimitError':
        return 'limit', 'Groq rate limit reached (HTTP 429).'
    if code in (401,403) or name in ('GroqError','StreamlitSecretNotFoundError','MissingKey'):
        return 'pause', 'Check GROQ_API_KEY and model access, then resume.'
    if name in ('APIConnectionError','APITimeoutError') or (code and code >= 500):
        return 'pause', 'Groq is temporarily unreachable. Check the connection and resume.'
    if code and code not in (400,422):
        return 'pause', f'Groq returned HTTP {code}. Check the model and account before resuming.'
    if name=='ValidationError':
        return 'failed','The response did not match the required review fields. Retry failed.'
    if name=='ValueError' and str(error) in ('Invalid secondary label','Invalid label or evidence','Missing repeat evidence','Invalid evidence quote'):
        return 'failed',str(error)+'. Retry failed.'
    return 'failed', f'{name} ' + (f'HTTP {code}' if code else 'during review processing')

def cooldown(db, model):
    row = db.execute('SELECT until_ts FROM cooldown WHERE model=?',(model,)).fetchone()
    return max(0, math.ceil(row[0]-time.time())) if row else 0

def limit_name(error):
    message=str(error).lower()
    for token,label in [('tpd','daily token limit'),('tpm','per-minute token limit'),
                        ('rpd','daily request limit'),('rpm','per-minute request limit')]:
        if re.search(r'\b'+token+r'\b',message):
            return label
    return 'rate limit'

def defer(db, model, error, attempt, minimum=0):
    seconds = max(minimum,retry_seconds(error, attempt))
    with db:
        db.execute('INSERT INTO cooldown VALUES (?,?) ON CONFLICT(model) DO UPDATE SET until_ts=max(until_ts,excluded.until_ts)',(model,time.time()+seconds))
    return cooldown(db,model)

def duration(seconds):
    minutes, sec = divmod(seconds,60)
    hours, mins = divmod(minutes,60)
    return (f'{hours}h ' if hours else '') + (f'{mins}m ' if minutes else '') + f'{sec}s'
