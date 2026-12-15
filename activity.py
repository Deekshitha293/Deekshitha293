from collections import Counter
from html import escape
import json, os, urllib.request, urllib.error
from pathlib import Path

def latest():
    def get(url):
        req = urllib.request.Request('https://api.github.com/'+url, headers={'Authorization':'Bearer '+os.environ['GH_TOKEN']})
        with urllib.request.urlopen(req,timeout=30) as response:
            return json.load(response)
    rows=[]
    for page in range(1,101):
        repos=get(f'users/Deekshitha293/repos?type=owner&per_page=100&page={page}')
        for repo in repos:
            if repo['name']=='Deekshitha293' or repo['fork'] or repo['private']:
                continue
            try:
                commits=get('repos/'+repo['full_name']+'/commits?per_page=100')
            except urllib.error.HTTPError as e:
                if e.code==409:
                    continue
                raise
            rows.extend((c['commit']['committer']['date'],repo['name']) for c in commits)
        if len(repos)<100:
            break
    return [name for _,name in sorted(rows,reverse=True)[:100]]

def render(names):
    assert names
    items=Counter(names).most_common()
    if len(items)>6:
        items=items[:5]+[('Other projects',sum(n for _,n in items[5:]))]
    h=96+len(items)*42
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}" font-family="Arial,sans-serif" fill="#e6edf3"><rect width="880" height="{h}" rx="12" fill="#0d1117"/><text x="24" y="35" font-size="21" font-weight="bold">Commits by project</text><text x="856" y="35" text-anchor="end" fill="#8b949e" font-size="16">Latest {len(names)} · public projects</text>']
    for i,(name,n) in enumerate(items):
        label={'Diffusion-Transformer-Based-on-Volumetric-Disease-Reconstruction':'3D disease reconstruction','Deekshitha293':'Profile README'}.get(name,name)
        if len(label)>25:
            label=label[:23]+'…'
        y=74+i*42
        w=538*n/items[0][1]
        svg.append(f'<g><title>{escape(name)} · {n}</title><text x="24" y="{y+6}" font-size="17">{escape(label)}</text><rect x="260" y="{y-7}" width="538" height="14" rx="6" fill="#182820"/><rect x="260" y="{y-7}" width="{w:.2f}" height="14" rx="6" fill="#39d353"/><text x="856" y="{y+6}" font-size="18" text-anchor="end">{n}</text></g>')
    return ''.join(svg)+'</svg>\n'

if __name__=='__main__':
    Path('activity.svg').write_text(render(latest()))
