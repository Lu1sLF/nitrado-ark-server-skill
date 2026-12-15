import json
import os; p=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(p+'src.html').read()
if "a.toggleAttribute('aria-current'" in s:
    a=s.index('function route(){'); b=s.index('let connected = false;')
    s=s[:a]+'''function route(){
  const t = TABS.includes(location.hash.slice(1)) ? location.hash.slice(1) : 'plan';
  document.querySelectorAll('[data-tab]').forEach(x => x.hidden = !connected || x.dataset.tab !== t);
  document.querySelectorAll('#tabs a').forEach(a => a.getAttribute('href') === '#' + t ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
}
'''+s[b:]
old="""['calc', imp.fail.length ? 'Check failed' : 'Checked ✓'].map((x, i) => i === 0 && imp.fail.length ? 'unsupported' : x)"""
s=s.replace(old,"""imp.fail.length ? ['unsupported','Check failed'] : ['calc','Checked ✓']""")
s=s.replace("(Math.round(n * 1000) / 1000).toString()","(Math.round(n * 1e6) / 1e6).toString()")
open(p+'src.html','w').write(s)
for tok,f in [("'__ENGRAMS__'",'engrams'),("'__ITEMS__'",'items'),("'__BREEDING__'",'breeding')]:
    assert tok in s, tok
    s=s.replace(tok,json.dumps(open(p+'data/'+f+'.txt').read().strip()).replace('<','\\u003c'))
open(p+'../index.html','w').write(s)
print('built', len(s))
