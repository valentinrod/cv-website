"""Actualiza github-activity.json: commits por día de Val en la rama principal de los repositorios
de la organización, más el total de pull requests. Requiere `gh` con sesión iniciada.
Solo guarda conteos por día; no guarda nombres de repositorios ni títulos.

    python3 scripts/github_activity.py && python3 scripts/build.py
"""
import json, subprocess, datetime, collections, os
USER, ORG = 'valentinrod', 'supertestco'
today = datetime.date.today()
week0 = today - datetime.timedelta(days=(today.weekday() + 1) % 7)      # domingo de esta semana
start = week0 - datetime.timedelta(weeks=52)                            # 53 columnas, como GitHub

def gh(path, jq):
    out = subprocess.run(['gh', 'api', '--paginate', path, '--jq', jq], capture_output=True, text=True)
    return [l for l in out.stdout.splitlines() if l.strip()]

month0 = week0 - datetime.timedelta(weeks=4)                               # el bloque del CV: 5 semanas
days, repos, seen, mrepos = collections.Counter(), set(), set(), set()
for repo in gh(f'orgs/{ORG}/repos?per_page=100', '.[].name'):
    for line in gh(f'repos/{ORG}/{repo}/commits?author={USER}&since={start}T00:00:00Z&per_page=100',
                   '.[] | "\\(.sha) \\(.commit.author.date[:10])"'):
        sha, day = line.split()
        if sha in seen: continue
        seen.add(sha); days[day] += 1; repos.add(repo)
        if day >= str(month0): mrepos.add(repo)
prs = [l.split() for l in gh(f'search/issues?q=author:{USER}+type:pr+org:{ORG}&per_page=100',
                             '.items[] | "\\(.created_at[:10]) \\(.pull_request.merged_at != null)"')]
mdays = {d: n for d, n in days.items() if d >= str(month0)}
mprs = [p for p in prs if p[0] >= str(month0)]
data = {'asOf': str(today), 'from': str(start), 'commits': sum(days.values()), 'prs': len(prs),
        'merged': sum(p[1] == 'true' for p in prs), 'repos': len(repos), 'activeDays': len(days),
        'month': {'from': str(month0), 'commits': sum(mdays.values()), 'prs': len(mprs),
                  'merged': sum(p[1] == 'true' for p in mprs), 'repos': len(mrepos), 'activeDays': len(mdays)},
        'days': dict(sorted(days.items()))}
json.dump(data, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'github-activity.json'), 'w'), indent=1)
print({k: v for k, v in data.items() if k != 'days'})
