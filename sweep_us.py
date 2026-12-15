import pathlib, re, subprocess
W='''labour:labor labours:labors laboured:labored labouring:laboring labourer:laborer labourers:laborers colour:color colours:colors coloured:colored colouring:coloring colourful:colorful colourless:colorless discolour:discolor discoloured:discolored colourway:colorway colourways:colorways grey:gray greys:grays greyish:grayish greyer:grayer greyest:grayest greyscale:grayscale centre:center centres:centers centred:centered centring:centering centrepiece:centerpiece centrepieces:centerpieces favour:favor favors:favors favored:favored favoring:favoring favorite:favorite favorites:favorites favourable:favorable favoured:favored favouring:favoring favours:favors favourably:favorably unfavourable:unfavorable unfavourably:unfavorably favouritism:favoritism flavour:flavor flavors:flavors behaviour:behavior behaviours:behaviors behavioural:behavioral behaviourally:behaviorally honour:honor honours:honors honoured:honored honouring:honoring honourable:honorable honourary:honorary dishonour:dishonor dishonoured:dishonored humour:humor neighbour:neighbor neighbours:neighbors neighbouring:neighboring neighbourhood:neighborhood rumour:rumor rumours:rumors harbour:harbor harbours:harbors armour:armor armoured:armored theatre:theater theatres:theaters metre:meter metres:meters litre:liter litres:liters fibre:fiber fibres:fibers calibre:caliber sombre:somber spectre:specter lustre:luster meagre:meager fertiliser:fertilizer fertilisers:fertilizers fertilised:fertilized fertilise:fertilize stabilise:stabilize stabilised:stabilized stabilising:stabilizing programme:program programmes:programs organise:organize organises:organizes organised:organized organising:organizing organisation:organization organisations:organizations reorganise:reorganize reorganised:reorganized realise:realize realises:realizes realised:realized realising:realizing recognise:recognize recognises:recognizes recognised:recognized recognising:recognizing apologise:apologize apologised:apologized apologising:apologizing analyse:analyze analysed:analyzed analysing:analyzing analyses:analyzes defence:defense defences:defenses offence:offense offences:offenses licence:license licences:licenses practise:practice practised:practiced practising:practicing travelling:traveling travelled:traveled traveller:traveler travellers:travelers cancelled:canceled cancelling:canceling cancellable:cancelable labelled:labeled labelling:labeling unlabelled:unlabeled modelling:modeling modelled:modeled fuelled:fueled fuelling:fueling levelled:leveled levelling:leveling signalled:signaled signalling:signaling jeweller:jeweler jewellers:jewelers jewellery:jewelry marvellous:marvelous fulfil:fulfill fulfilment:fulfillment enrol:enroll enrols:enrolls enrolment:enrollment enrolments:enrollments instil:instill skilful:skillful wilful:willful whilst:while amidst:amid amongst:among ageing:aging pyjamas:pajamas aluminium:aluminum optimise:optimize optimised:optimized optimising:optimizing prioritise:prioritize prioritised:prioritized prioritising:prioritizing minimise:minimize minimised:minimized minimising:minimizing maximise:maximize maximised:maximized maximising:maximizing utilise:utilize utilised:utilized utilising:utilizing utilisation:utilization finalise:finalize finalised:finalized summarise:summarize summarised:summarized authorise:authorize authorised:authorized customise:customize customised:customized specialise:specialize specialised:specialized specialising:specializing capitalise:capitalize capitalised:capitalized emphasise:emphasize emphasised:emphasized characterise:characterize characterised:characterized criticise:criticize criticised:criticized cheque:check cheques:checks tyre:tire tyres:tires catalogue:catalog catalogues:catalogs catalogued:cataloged analogue:analog towards:toward afterwards:afterward learnt:learned spelt:spelled judgement:judgment judgements:judgments acknowledgement:acknowledgment acknowledgements:acknowledgments sceptic:skeptic sceptical:skeptical manoeuvre:maneuver plough:plow draught:draft kerb:curb'''
M={k:v for k,v in (x.split(':') for x in W.split()) if k!=v}
R=re.compile(r'\b('+'|'.join(sorted(M,key=len,reverse=True))+r')\b',re.I)
X=re.compile(r'https?://[^\s"<>]+|\b\w+(?:-\w+){2,}\b|Under Armour|aria-labelledby')
def sw(s):
    h=[]
    def k(m): h.append(m.group(0)); return '\x00%d\x00'%(len(h)-1)
    s=X.sub(k,s)
    def r(m):
        w=m.group(0); n=M[w.lower()]
        return n.upper() if w.isupper() else (n[0].upper()+n[1:] if w[0].isupper() else n)
    s=R.sub(r,s)
    for i,x in enumerate(h): s=s.replace('\x00%d\x00'%i,x)
    return s
SKIPPARTS={'.git','node_modules','vendor','dist','build','.github'}
EXTS={'','.html','.htm','.css','.js','.mjs','.json','.md','.mdx','.txt','.xml','.svg','.csv','.toml'}
changed=0
for p in pathlib.Path('.').rglob('*'):
    if not p.is_file() or (set(p.parts)&SKIPPARTS): continue
    if p.suffix.lower() not in EXTS: continue
    if 'package-lock' in p.name or 'chart.umd' in p.name: continue
    if p.stat().st_size>3_000_000: continue
    try: t=p.read_text(encoding='utf-8')
    except Exception: continue
    n='\n'.join(sw(l) for l in t.split('\n'))
    if n!=t:
        p.write_text(n,encoding='utf-8'); changed+=1
print('changed',changed)
if changed:
    subprocess.run(['git','config','user.name','github-actions[bot]'],check=True)
    subprocess.run(['git','config','user.email','41898282+github-actions[bot]@users.noreply.github.com'],check=True)
    subprocess.run(['git','add','-A'],check=True)
    if subprocess.run(['git','diff','--cached','--quiet']).returncode!=0:
        subprocess.run(['git','commit','-m','Use American spelling across the repo'],check=True)
        subprocess.run(['git','push'],check=True)
