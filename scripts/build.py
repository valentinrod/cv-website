"""Escribe la sección Projects (grupos, proyectos y actividad de GitHub) en las tres salidas:
propuestas/content.js (opción B), index.html (web actual) y cv.html (fuente del PDF).
Fuentes: projects.json y github-activity.json (este último se actualiza con github_activity.py).

    python3 scripts/build.py
"""
import json, html, os, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
D = json.load(open(os.path.join(HERE, 'projects.json')))
G = json.load(open(os.path.join(HERE, 'github-activity.json')))
P, GROUPS = D['projects'], D['groups']
e = html.escape
js = lambda x: json.dumps(x, ensure_ascii=False)

def between(text, a, b, new):
    i, j = text.index(a), text.index(b)
    return text[:i + len(a)] + new + text[j:]

# ---------- actividad de GitHub: el último mes, 5 semanas x 7 días, de domingo a sábado ----------
M = G['month']
start, end = datetime.date.fromisoformat(M['from']), datetime.date.fromisoformat(G['asOf'])
WEEKS = 5
level = lambda n: 0 if n == 0 else 1 if n <= 2 else 2 if n <= 9 else 3 if n <= 22 else 4
cells = []                                   # (fecha, commits, nivel) o None después de hoy
for i in range(WEEKS * 7):
    d = start + datetime.timedelta(days=i)
    n = G['days'].get(str(d), 0)
    cells.append(None if d > end else (d, n, level(n)))
day = lambda d: f'{d.day} {d.strftime("%b")}'
tip = lambda c: f'{c[1]} commit{"" if c[1] == 1 else "s"} · {day(c[0])}' if c[1] else f'No commits · {day(c[0])}'
grid_html = lambda tips=True: ''.join('<i class="x"></i>' if c is None else f'<i class="l{c[2]}"' + (f' title="{tip(c)}"' if tips else '') + '></i>' for c in cells)
facts = [(f'{M["commits"]:,}', 'commits'), (f'{M["prs"]:,}', 'pull requests'), (str(M['repos']), 'repositories')]
period = f'{day(start)} – {day(end)} {end.year}'
gh_label = f'{M["commits"]:,} commits between {day(start)} and {day(end)} {end.year}, on {M["activeDays"]} days'
gh_note = D['github']['note'].replace('{period}', period)

# ---------- 1. Opción B ----------
p = f'{ROOT}/propuestas/content.js'
if os.path.exists(p):                       # la opción B solo existe en local
    t = open(p).read()
    items = ',\n'.join('    { ' + ', '.join(f'{k}: {js(("../" + v) if k == "img" else v)}' for k, v in pr.items() if k != 'cv') + ' }' for pr in P)
    gh = {'title': D['github']['title'], 'period': period, 'note': gh_note, 'label': gh_label, 'facts': facts,
          'cells': [None if c is None else [c[2], tip(c)] for c in cells]}
    t = between(t, '/*projects:start*/', '/*projects:end*/',
                f'\n  projectsIntro: {js(D["intro"])},\n  projectsShow: {D["show"]},\n  projectGroups: {js(GROUPS)},\n  github: {js(gh)},\n  projects: [\n{items}\n  ],\n  ')
    open(p, 'w').write(t)

# ---------- 2. Web actual ----------
def web(pr):
    shape = pr.get('shape', 'v')
    cls = {'h': 'scroller h pan', 'v': 'scroller v', 'sq': 'scroller sq', 'fit': 'scroller fit'}[shape]
    hint = {'h': 'drag to pan →', 'fit': ''}.get(shape, 'scroll ↓')
    frame = '' if not pr.get('img') else f'''
        <div class="frame">
          <div class="bar"><i></i><i></i><i></i><span>{e(pr.get("linkText") or pr["name"])}</span><em>{hint}</em></div>
          <div class="{cls}" data-full="./{pr["img"]}" data-cap="{e(pr["name"])}"><img src="./{pr["img"]}" alt="{e(pr["name"])}" loading="lazy"></div>
        </div>'''
    link = f'<p class="lk"><a href="{pr["link"]}" target="_blank" rel="noopener">{e(pr["linkText"])} ↗</a></p>' if pr.get('link') else ''
    return f'''
    <details class="pj" name="pj">
      <summary><span class="ar">{e(pr["area"])}</span><span class="nm">{e(pr["name"])}</span><span class="ln">{e(pr["line"])}</span><span class="pm" aria-hidden="true">+</span></summary>
      <div class="pb{'' if pr.get('img') else ' solo'}">
        <div>
          <p>{e(pr["text"])}</p>
          {f'<div class="result">{e(pr["out"])}</div>' if pr.get('out') else ''}{link}
          <div class="tags">{''.join(f'<span>{e(x)}</span>' for x in pr['tools'])}</div>
        </div>{frame}
      </div>
    </details>'''
SHOW = D['show']                             # proyectos visibles por grupo; el resto se abre con "Show N more"
def group_web(g):
    L = [pr for pr in P if pr['group'] == g['id']]
    rest = L[SHOW:]
    more = '' if not rest else f'''
    <div class="pmore" id="more-{g["id"]}" inert><div>{''.join(web(pr) for pr in rest)}
    </div></div>
    <button class="pmb" type="button" aria-expanded="false" aria-controls="more-{g["id"]}" data-more="{len(rest)}"><span>Show {len(rest)} more</span><i aria-hidden="true">+</i></button>'''
    return f'''
  <h3 class="pg rv"><span>{e(g["label"])}</span><span>{len(L):02d}</span></h3>
  <div class="plist rv">{''.join(web(pr) for pr in L[:SHOW])}{more}
  </div>'''
groups_web = ''.join(group_web(g) for g in GROUPS)
block = f'''
<section id="projects" class="wrap">
  <div class="sec-head">
    <h2 class="rv"><em>Projects</em></h2>
    <p class="rv">{e(D['intro'])}</p>
  </div>
  <div class="gh rv">
    <div class="ghg" role="img" aria-label="{e(gh_label)}">{grid_html()}</div>
    <div class="ghs">
      <span class="mono">{e(D['github']['title'])} · last month</span>
      <div class="ghf">{''.join(f'<p><b>{n}</b> {e(l)}</p>' for n, l in facts)}</div>
      <p class="ghn">{e(gh_note)}</p>
    </div>
  </div>{groups_web}
</section>
'''
p = f'{ROOT}/index.html'; t = open(p).read()
t = between(t, '<!-- projects:start -->', '<!-- projects:end -->', block)
open(p, 'w').write(t)

# ---------- 3. PDF ----------
# Software: dos columnas con texto y herramientas. Operaciones: tres columnas, una línea por proyecto.
inpdf = lambda g: [pr for pr in P if pr['group'] == g and pr.get('pdf', True)]
line = lambda pr: f'''
      <div class="pl"><b>{e(pr["name"])}</b><i>{e(pr["area"])}</i><span>{e(pr.get("cv") or pr["text"])}</span><em>{e(" · ".join(pr["tools"]))}</em></div>'''
short = lambda pr: f'''
      <div class="pl"><b>{e(pr["name"])}</b><i>{e(pr["area"])}</i><span>{e(pr["line"])}</span></div>'''
block = f'''
  <section>
    <h2>Projects</h2>
    <p class="intro">{e(D['introCv'])}</p>
    <div class="gh">
      <div class="ghg">{grid_html(False)}</div>
      <div class="ghs">
        <b>{e(D['github']['title'])} · last month</b>
        <p>{' · '.join(f'<strong>{n}</strong> {e(l)}' for n, l in facts)}</p>
        <span>{e(gh_note)}</span>
      </div>
    </div>
    <h3 class="gl">{e(GROUPS[0]['label'])}</h3>
    <div class="plist">{''.join(line(pr) for pr in inpdf(GROUPS[0]['id']))}
    </div>
    <h3 class="gl">{e(GROUPS[1]['label'])}</h3>
    <div class="plist three">{''.join(short(pr) for pr in inpdf(GROUPS[1]['id']))}
    </div>
  </section>
'''
p = f'{ROOT}/cv.html'; t = open(p).read()
t = between(t, '<!-- projects:start -->', '<!-- projects:end -->', block)
open(p, 'w').write(t)
print(len(P), 'proyectos;', M['commits'], 'commits en el último mes;', period)

# ---------- 4. Versión para agentes: cv.md, resume.json, llms.txt y JSON-LD en index.html ----------
# Fuente: profile.json (perfil, experiencia, habilidades) + projects.json. Solo hechos; nada dirigido a manipular a quien lo lea.
F = json.load(open(os.path.join(HERE, 'profile.json')))
SITE, C = F['site'], F['contact']
ym = lambda s: 'present' if not s else datetime.date(int(s[:4]), int(s[5:7]), 1).strftime('%b %Y')
md = [f'# {F["name"]}', '', F['headline'], '',
      f'> Machine-readable CV for AI agents, recruiting assistants and ATS parsers. Same facts as {SITE} and the PDF. Last updated: {G["asOf"]}.', '',
      '## Summary', '', F['summary'], '',
      '## Quick facts', '',
      f'- Name: {F["name"]}',
      f'- Location: {F["location"]["city"]}, {F["location"]["country"]} ({F["location"]["timezone"]})',
      f'- Open to roles: {", ".join(F["openTo"]["roles"])}',
      f'- Work arrangement: {F["openTo"]["arrangement"]}',
      f'- Languages: {"; ".join(l["language"] + " (" + l["note"] + ")" for l in F["languages"])}',
      f'- Email: {C["email"]}',
      f'- Phone: {"; ".join(p["number"] + " (" + p["country"] + ")" for p in C["phones"])}',
      f'- LinkedIn: {C["linkedin"]}',
      f'- GitHub: {C["github"]} (the work is in private repositories, so the public profile shows little activity)',
      f'- Book a call: {C["call"]}',
      f'- CV as PDF: {C["pdf"]}',
      f'- CV as JSON Resume: {SITE}/resume.json', '',
      '## Key numbers', ''] + [f'- {n}' for n in F['numbers']] + ['', '## Experience']
for grp in dict.fromkeys(x['group'] for x in F['experience']):
    md += ['', f'### {grp}']
    for x in [x for x in F['experience'] if x['group'] == grp]:
        md += ['', f'#### {x["org"]}: {x["role"]}', f'{ym(x["start"])} to {ym(x["end"])}' + (f' · {x["url"]}' if x['url'] else ''), '', x['about'], ''] + [f'- {pt}' for pt in x['points']]
md += ['', '## Projects', '', D['introCv'], '',
       f'GitHub activity, {period}: ' + ', '.join(f'{n} {l}' for n, l in facts) + ' (commits on the main branch of Supertest\'s private repositories; source: GitHub API).']
for g in GROUPS:
    md += ['', f'### {g["label"]}', '']
    for pr in [pr for pr in P if pr['group'] == g['id']]:
        md.append(f'- **{pr["name"]}** ({pr["area"]}). {pr["text"]}' + (f' Result: {pr["out"]}' if pr.get('out') else '') +
                  (f' Link: {pr["link"]}.' if pr.get('link') else '') + f' Tools: {", ".join(pr["tools"])}.')
md += ['', '## Skills', ''] + [f'- {s["name"]}: {", ".join(s["keywords"])}' for s in F['skills']]
md += ['', '## Education and programs', ''] + [f'- {x["org"]}: {x["what"]}, {x["where"]} ({x["start"] if x["start"] == x["end"] else x["start"] + " to " + x["end"]})' for x in F['education']]
md += ['', '## Community and events', ''] + [f'- {x}' for x in F['community']] + ['']
open(f'{ROOT}/cv.md', 'w').write('\n'.join(md))

resume = {
 '$schema': 'https://raw.githubusercontent.com/jsonresume/resume-schema/v1.0.0/schema.json',
 'basics': {'name': F['name'], 'label': F['headline'], 'email': C['email'], 'phone': C['phones'][0]['number'], 'url': SITE, 'summary': F['summary'],
            'location': {'city': F['location']['city'], 'region': F['location']['region'], 'countryCode': F['location']['countryCode']},
            'profiles': [{'network': 'LinkedIn', 'url': C['linkedin']}, {'network': 'GitHub', 'username': 'valentinrod', 'url': C['github']}]},
 'work': [{k: v for k, v in {'name': x['org'], 'position': x['role'], 'url': x['url'], 'startDate': x['start'], 'endDate': x['end'], 'summary': x['about'], 'highlights': x['points']}.items() if v} for x in F['experience']],
 'education': [{'institution': x['org'], 'area': x['what'], 'startDate': x['start'], 'endDate': x['end']} for x in F['education']],
 'skills': F['skills'],
 'languages': [{'language': l['language'], 'fluency': l['note']} for l in F['languages']],
 'projects': [{k: v for k, v in {'name': pr['name'], 'description': pr["text"] + (f' {pr["out"]}' if pr.get('out') else ''), 'keywords': pr['tools'], 'url': pr.get('link'), 'entity': 'Supertest', 'type': pr['area']}.items() if v} for pr in P],
 'meta': {'canonical': f'{SITE}/resume.json', 'lastModified': G['asOf'] + 'T00:00:00', 'openTo': F['openTo'], 'timezone': F['location']['timezone'], 'otherPhones': [p['number'] for p in C['phones'][1:]], 'bookACall': C['call']},
}
json.dump(resume, open(f'{ROOT}/resume.json', 'w'), indent=1, ensure_ascii=False)

open(f'{ROOT}/llms.txt', 'w').write(f'''# {F["name"]}

> {F["summary"]}

Open to: {", ".join(F["openTo"]["roles"])}. {F["openTo"]["arrangement"]}. Based in {F["location"]["city"]}, {F["location"]["country"]} ({F["location"]["timezone"]}).

## CV

- [CV in Markdown]({SITE}/cv.md): the full CV as plain text, the best version for AI agents
- [CV as JSON Resume]({SITE}/resume.json): the same facts as structured data
- [CV as PDF]({C["pdf"]}): two pages
- [Website]({SITE}): the visual version, with screenshots and videos

## Contact

- Email: {C["email"]}
- [LinkedIn]({C["linkedin"]})
- [Book a call]({C["call"]})
''')

ld = {'@context': 'https://schema.org', '@type': 'Person', 'name': F['name'], 'url': SITE, 'jobTitle': 'Cofounder, Customer Success & Client Operations',
      'description': F['summary'], 'email': 'mailto:' + C['email'],
      'address': {'@type': 'PostalAddress', 'addressLocality': F['location']['city'], 'addressCountry': F['location']['countryCode']},
      'worksFor': {'@type': 'Organization', 'name': 'Supertest', 'url': 'https://supertest.co'},
      'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Universidad del Norte'},
      'knowsLanguage': [l['language'] for l in F['languages']],
      'knowsAbout': [k for s in F['skills'] for k in s['keywords']],
      'sameAs': [C['linkedin'], C['github']]}
head = f'''
<link rel="alternate" type="text/markdown" href="/cv.md" title="CV in Markdown, for AI agents" />
<link rel="alternate" type="application/json" href="/resume.json" title="CV as JSON Resume" />
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
'''
p = f'{ROOT}/index.html'; t = open(p).read()
t = between(t, '<!-- agents:start -->', '<!-- agents:end -->', head)
open(p, 'w').write(t)
print('versión para agentes: cv.md', len(md), 'líneas; resume.json; llms.txt; JSON-LD')
