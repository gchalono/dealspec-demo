"""Compare exact accepted-remediation baseline and presentation candidate offline."""
from pathlib import Path
import sys, hashlib, re
baseline=Path(sys.argv[1]).read_bytes()
candidate=(Path(__file__).resolve().parent.parent/'index.html').read_bytes()
def script(s):return s.split(b'<script>')[1].split(b'</script>')[0]
a,b=script(baseline),script(candidate)
assert b.startswith(a), 'Original code/data modified'
def engine(s):return s[s.index(b'const F='):s.index(b'const money=')]
assert engine(a)==engine(b)
print('PASS entire original script, including evidence, findings, rights, waterfall and holder attribution, is byte-identical prefix.')
print('Engine SHA-256:',hashlib.sha256(engine(b)).hexdigest())
