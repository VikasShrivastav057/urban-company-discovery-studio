"""One background classification run per database in this Streamlit server."""
import json
import sqlite3
import threading
import time
from contextlib import closing
from pathlib import Path
from processing import cooldown, defer, describe, duration, limit_name

_lock = threading.Lock()
_jobs = {}
BASE_GAP = 4
MAX_RETRIES = 6

class Job:
    def __init__(self, path, scope, model, size):
        self.path, self.scope, self.model = path, scope, model
        self.size = size
        self.done = 0
        self.revision = 0
        self.message = 'Starting'
        self.until = 0
        self.stop = threading.Event()
        self.finished = threading.Event()

    @property
    def active(self):
        return not self.finished.is_set()

    def status(self):
        if self.stop.is_set() and self.active:
            return 'Pausing after the current request'
        wait = max(0, int(self.until-time.time()+0.999))
        suffix = f' · next request in {duration(wait)}' if wait and self.active else ''
        return f'{self.message}{suffix} · {self.done:,} of {self.size:,} handled in this run'

    def wait(self, seconds, message):
        self.message = message
        self.until = time.time()+seconds
        self.stop.wait(seconds)
        self.until = 0

    def run(self, rows, classify):
        try:
            with closing(sqlite3.connect(self.path,timeout=30)) as db:
                gap = BASE_GAP
                for k, text in rows:
                    if self.stop.is_set():
                        break
                    if db.execute('SELECT 1 FROM labels WHERE k=?',(k,)).fetchone():
                        self.done += 1
                        continue
                    attempt = 0
                    while not self.stop.is_set():
                        delay = cooldown(db,self.model)
                        if delay:
                            self.wait(delay,'Waiting for Groq (HTTP 429)')
                            continue
                        self.message = 'Analysing a review'
                        try:
                            label = classify(text)
                        except Exception as exc:
                            kind, message = describe(exc)
                            if kind == 'limit':
                                delay = defer(db,self.model,exc,attempt,min(600,BASE_GAP*2**attempt))
                                attempt += 1
                                gap = min(60,max(BASE_GAP,gap*2))
                                if attempt > MAX_RETRIES or delay > 86400:
                                    self.message = 'Paused after repeated or extended limits. Check Groq limits and resume later'
                                    return
                                self.wait(delay,f'Groq {limit_name(exc)} (HTTP 429). Automatic retry {attempt} of {MAX_RETRIES}')
                                continue
                            if kind == 'pause':
                                self.message = message
                                return
                            with db:
                                db.execute('INSERT OR REPLACE INTO failures VALUES (?,?)',(k,message))
                        else:
                            with db:
                                db.execute('INSERT OR REPLACE INTO labels VALUES (?,?)',(k,json.dumps(label)))
                                db.execute('DELETE FROM failures WHERE k=?',(k,))
                        self.done += 1
                        self.revision += 1
                        break
                    if self.done < self.size and gap:
                        self.wait(gap,'Spacing requests')
                self.message = 'Paused. Saved results are safe' if self.stop.is_set() else 'Run finished. Check the failed count'
        except Exception as exc:
            self.message = f'Processing stopped ({type(exc).__name__}). Check database access and resume'
        finally:
            self.finished.set()
            self.revision += 1

def current(path):
    with _lock:
        return _jobs.get(Path(path).resolve())

def start(path,scope,model,rows,classify):
    path=Path(path).resolve()
    with _lock:
        previous=_jobs.get(path)
        if previous and previous.active:
            return previous
        job=Job(path,scope,model,len(rows))
        _jobs[path]=job
        threading.Thread(target=job.run,args=(rows,classify),daemon=True,name='review-classification').start()
        return job
