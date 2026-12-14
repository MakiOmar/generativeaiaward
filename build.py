from pathlib import Path
import html,re,json,math
out=Path('dist')
import posixpath
def relativize(markup,path):
    # Rewrite root-absolute internal URLs as paths relative to the page being written,
    # so the same file works at a domain root or inside a subfolder.
    depth=0 if path in ('','404') else path.count('/')+1
    here='/'.join(['_']*depth) or '.'
    def one(url):
        if not url.startswith('/') or url.startswith('//'):return url
        core,tail=re.match(r'^([^?#]*)(.*)$',url).groups()
        target=core[1:]
        if target=='' or target.endswith('/'):
            rel=posixpath.relpath(target.rstrip('/') or '.',here)
            if rel=='.':rel='./'
            elif not rel.startswith('.'):rel='./'+rel
            if not rel.endswith('/'):rel+='/'
            return rel+tail
        rel=posixpath.relpath(target,here)
        return (rel if rel.startswith('.') else './'+rel)+tail
    def attr(m):return m.group(1)+'="'+one(m.group(2))+'"'
    markup=re.sub(r'(href|src)="([^"]*)"',attr,markup)
    return re.sub(r'url=(/[^"\';,]*)',lambda m:'url='+one(m.group(1)),markup)
src=Path('home.html').read_text().splitlines()
def part(a,b):return '\n'.join(src[a:b+1]).replace('href="worksheet','href="/worksheet').replace('href="ggaia','href="/ggaia')
A='about'
B='benefits-for-winners'
C='award-categories'
E='application-process'
J='award-criteria'
W='winners'
F='faqs'
D='apply-now'
T='terms-and-conditions'
R='privacy-policy'
H='contact'
years={2026:'fourth-cycle-winners',2025:'third-cycle-winners',2024:'second-cycle-winners',2023:'first-cycle-winners'}
groups=[('The award',[(A,'About the award'),(B,'Why enter'),(H,'Contact')]),('Categories',[(C,'All categories'),(C+'/#provider','Solution providers'),(C+'/#implementer','Implementers')]),('How to enter',[(E,'Entry guide'),(E+'/#eligibility','Eligibility'),(E+'/#fees','Entry fees'),(E+'/#dates','Key dates'),(F,'FAQs')]),('Judging',[(J,'Criteria & weights'),(J+'/#process','Selection process')]),('Winners',[(W,'All winners')]+[(v,str(k)+' winners') for k,v in years.items()])]
def link(path,label,cls=''):
    url='/'+path+('/' if path and '#' not in path else '')
    return f'<a class="{cls}" href="{url}">{label}</a>'
def cta(p=D,t='Prepare an entry',q=E,u='Entry guide'):
    return '<div class="actions end">'+link(p,t,'primary')+link(q,u,'under')+'</div>'
foot='<footer><div class="directory">'+''.join('<div><b>'+name+'</b>'+''.join(link(*item) for item in items)+'</div>' for name,items in groups)+'</div><div class="legal"><span>Global Generative AI Award · Private preview</span>'+link(T,'Terms & conditions')+link(R,'Privacy policy')+'<a href="https://www.linkedin.com/company/ai-award/">LinkedIn ↗</a></div></footer>'
def art(n):
    lines=''
    for i in range(35):
        a=i*3.9+n*22
        lines+=f'<ellipse cx="210" cy="105" rx="154" ry="{34+i*1.15}" transform="rotate({a} 210 105)" stroke="hsl({265+i*2},85%,{73+i*.52}%)"/>'
    return '<svg class="weave" viewBox="0 0 420 210" aria-hidden="true" fill="none" stroke-width=".85">'+lines+'</svg>'
def page(path,title,intro,content,tag='Cycle five · 2027',parent=None):
    nav=''
    for name,items in groups:
        act='current' if any(path.split('/')[0]==t[0] for t in items) else ''
        nav+=f'<div class="group {act}">'+link(items[0][0],name)+f'<button class="expand" aria-label="{name} menu" aria-expanded="false">⌄</button><div class="submenu" hidden>'+''.join(link(*t) for t in items)+'</div></div>'
    head='<header><a href="/" aria-label="Global Generative AI Award home"><img src="/brand.webp" alt="Global Generative AI Award"></a><button id="toggle" aria-expanded="false" aria-controls="menu">Menu ☰</button><nav id="menu" aria-label="Main navigation">'+nav+'</nav>'+link(D,'Prepare entry','primary')+'</header>'
    crumbs=link('','Home')+(' / '+link(*parent) if parent else '')
    banner=f'<div class="trail">{crumbs} / {title}</div><div class="banner"><div><span class="kicker">{tag.upper()}</span><h1>{title}</h1><p>{intro}</p></div>{art(sum(map(ord,path))%9)}</div>' if path else ''
    target=out/path/'index.html' if path!='404' else out/'404.html'
    target.parent.mkdir(exist_ok=True,parents=True)
    desc=html.escape(html.unescape(re.sub('<[^>]*>','',intro)))
    target.write_text(relativize(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Global Generative AI Award</title><meta name="description" content="{desc}"><meta name="robots" content="noindex"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/pages.css"></head><body><a class="skip" href="#top">Skip to content</a>'+head+'<main id="top">'+banner+content+'</main>'+foot+'<script src="/main.js"></script><script src="/site.js"></script>'+('' if path else '<script src="/orbit.js"></script>')+'</body></html>',path))
def rows(items):
    return ''.join(f'<div class="row"><h3>{a}</h3><div>{b}</div></div>' for a,b in items)
def block(title,items,buttons=''):
    return '<section><h2>'+title+'</h2>'+rows(items)+buttons+'</section>'
cats=re.findall('<dt>(.*?)</dt>\\s*<dd>(.*?)</dd>',part(34,69))
slugs=['products-platforms','agents-workflow-automation','infrastructure-security-trust','operations-knowledge','customer-public-services','health-education-social-impact']
examples=[
('A research assistant that produces cited summaries for analysts.','Compare the accuracy of citations and the time needed to produce a verified brief with the previous research process.','Include an anonymized sample of briefs, the review method and the proportion of claims supported by sources.'),
('An agent that reads requests, checks inventory and prepares orders for approval.','Report the share of tasks completed correctly, the rate of human intervention and time saved per completed request.','Document the approval boundary and show how exceptions were handled in a real pilot.'),
('A testing platform that checks generated answers for factual errors before release.','Compare detection rates on the same set of cases. Include false alarms, missed issues and the cost per evaluation.','Describe how reference answers were validated and provide a dated test report.'),
('An internal service that helps employees find the current policy and draft a response.','Measure time to a correct answer and rework before and after rollout for comparable teams.','Provide audit results, usage records and the dates of policy revisions.'),
('A public service that explains application requirements in several languages.','Compare first-time completion, repeat contacts and accessibility outcomes across languages.','Show anonymized service records and explain how staff resolved incorrect guidance.'),
('A learning tool that adapts practice exercises to individual needs.','Compare learning gains across equivalent assessment periods. Identify differences in access and outcomes.','Describe the population, assessment method, consent arrangements and educator oversight.')]
cards=''
for i,((name,desc),slug,(example,measure,proof)) in enumerate(zip(cats,slugs,examples)):
    route='Solution providers' if i<3 else 'Implementers'
    path=C+'/'+slug
    if i in [0,3]:cards+=f'<h2 id="{"provider" if i==0 else "implementer"}">{route}</h2>'
    cards+=f'<a class="category" href="/{path}/"><b>0{i+1}</b><span><strong>{name}</strong>{desc}</span><i>↗</i></a>'
    page(path,name,desc,block('Building your case',[('Illustrative project',example),('Measures to consider',measure),('Evidence to prepare',proof),('Check the fit','Choose this category if your strongest evidence concerns '+('the product’s capabilities for users.' if i<3 else 'the results of adoption in your organization.')+' A joint project needs one entry in a single category.')],f'<div class="actions end"><a class="primary" href="/apply-now/?category={slug}">Draft in this category</a>'+link(J,'Review scoring','under')+'</div>'),route+' · 2027 proposal',(C,'Categories'))
page(C,'Award categories','Choose a product if you built the solution for others. Choose an implementation if you want judges to assess what changed in your organization.','<section class="catalog">'+cards+cta(E,'How to enter',H,'Ask about category fit')+'</section>','2027 proposal · Two routes')
dates=part(12,33)
score=part(72,96)
guide=part(97,132)
home=part(2,132).replace('<main id="top">','').replace('href="#categories"','href="/award-categories/"').replace('href="#guide"','href="/apply-now/"').replace('href="#assessment"','href="/award-criteria/"')
for i,(name,desc) in enumerate(cats): home=home.replace('<dt>'+name+'</dt>','<dt>'+link(C+'/'+slugs[i],name)+'</dt>')
for marker,buttons in [('categories',cta(C,'Explore all categories',E+'/#fees','Fees & deadlines')),('winners',cta(W,'Browse all winners',years[2026],'2026 results')),('assessment',cta(J,'Explore judging criteria',J+'/#process','Selection process')),('guide',cta(E,'Full entry guide',F,'FAQs'))]:
    pos=home.index('</section>',home.index('<section id="'+marker+'"'))
    home=home[:pos]+buttons+home[pos:]
benefits=[
 ('Official Digital Certificate','Receive a digital certificate bearing the winner’s name, award title and year. Use it in your institutional records and presentations.'),
 ('Official Winner Badge','Display your achievement on your website, in presentations and in reports using the official winner badge.'),
 ('Public Winners Directory','Your name and award appear in the '+link(W,'public winners directory')+'. Share your cycle page with clients and colleagues.'),
 ('Winner Media Kit','Use ready-to-adapt announcement copy and artwork to share the news with your team, customers and the media.'),
 ('Email Signature Badge','Add a compact version of the winner badge to your email signature.'),
 ('Official Recognition Letter','Use a formal letter confirming your award in proposals, company records and stakeholder communications.'),
 ('Dedicated Winner Profile','Share an individual page for your organization and its winning project, with details approved for publication.'),
 ('Official Award Citation','Receive a short statement explaining what distinguished your entry, based on the judges’ assessment.'),
 ('Commercial Usage Rights','Use your badge in advertising, product marketing and sales materials without additional licensing fees. Keep the original category and year visible and limit claims to the recognized work.'),
 ('Lifetime Recognition','Continue to reference your achievement indefinitely, using the original award year and category.')]
groups2027=[('Official Recognition',[0,5,7,9]),('Global Visibility',[2,6]),('Marketing & Branding',[1,3,4,8])]
included='<p class="included">All winner benefits are included in the entry fee. No additional winner fees. No annual licensing fees.</p>'

feedback='All entrants can order an optional feedback report for $299 per project, regardless of the outcome. It is separate from the entry fee and all ten winner benefits. Purchasing a report has no effect on judging.'
overview='<div class="perks">'+''.join('<div><h3>'+label+'</h3><ul>'+''.join('<li>'+benefits[n][0]+'</li>' for n in ns)+'</ul></div>' for label,ns in groups2027)+'</div>'
home=home.replace('<section id="winners">','<section class="perks-home"><p class="kicker">WINNER BENEFITS · 2027</p><h2>What winners receive</h2>'+overview+included+link(B,'Explore winner benefits','under')+'</section><section id="winners">')
page('','2027 · Cycle five','Explore the 2027 Global Generative AI Award, find a category and prepare your submission.',home)
page(J,'Judging criteria','Five questions carry 100 points in total. Use the weights to decide where to focus your evidence.',score.replace('id="process"','id="process" open')+block('How to present a result',[('Define the comparison','Describe the same task, population and time period before and after adoption. Identify any changes in staffing or volume.'),('Show the calculation','For example, a fall from 40 to 30 minutes per case is a 25% reduction. Report how many cases you measured and whether the error rate changed.'),('Make it verifiable','Point to a specific table, page or source. Explain any limits on what the evidence can establish.')],cta()),'Proposed assessment framework')
page(A,'About the award','The Global Generative AI Award recognizes teams that can show what generative AI has changed for people and organizations.',block('What the award recognizes',[('Solutions built for others','Developers and providers can demonstrate the quality and reliability of products, agents and the infrastructure behind them.'),('Results in practice','Organizations can show how a deployment or pilot changed a service, improved an operation or delivered a measurable benefit to a community.'),('Who runs the award','Innovative AI organizes and manages the award. For questions about eligibility or the competition, '+link(H,'contact the award team')+'.'),('Previous editions','Browse '+link(W,'the first four cycles')+' to see which achievements received recognition under each year’s categories.')],cta(B,'Why enter',J,'How judging works')))

records={2026:json.loads((out/'main.js').read_text().split('= ',1)[1].split(';',1)[0].replace("'",'"'))}
for y,data in enumerate(['''Dubai Roads and Transport Authority|Government Services|UAE
CapitaLand|Business Sector|Singapore
Lilt|Business Sector|USA
Yseop|Healthcare and Life Sciences|France
Phani Burra|Individual Innovators · Creative Generative AI Users|USA
Yangchen Huang|Individual Innovators · Creative Generative AI Users|USA''','''HatchWorks AI|Generative AI Solution Providers|USA
Vitalplay|Healthcare and Life Sciences|UAE
TELUS|Social and Environmental Impact|Canada
Saurabh Bhutyani|Creative Generative AI Users|USA
Sriram Sagi|Generative AI Developers and Programmers|USA''','''Dun & Bradstreet|Best Enterprise AI Innovation|USA
FanHero|Best Digital Engagement AI Platform|USA
John Snow Labs|Best Healthcare AI Application|USA
MiTAC Information Technology Corp|Best Training & Workforce Development AI|Taiwan
Monks|Best Marketing & Creative AI Solution|Great Britain
WTS PSP AI GmbH|Best Tax & Compliance AI Solution|Germany
Dubai Culture & Arts Authority|Best Education & Research AI|UAE
Dubai Municipality|Best Public Sector Generative AI|UAE
RX Reader AI|Best Healthcare & Life Sciences AI|Canada
TELUS|Best Social & Environmental Impact AI|Canada'''],2023):
    records[y]=[l.split('|')+['' if y!=2025 else 'Creators' if i<6 else 'Implementers'] for i,l in enumerate(data.replace('UAE','United Arab Emirates').replace('USA','United States').splitlines())]
def archive(year=None):
    bar='<div class="years">'+link(W,'All cycles','' if year else 'selected')+''.join(link(v,str(k),'selected' if k==year else '') for k,v in years.items())+'</div>'
    body=''
    for y in years:
        if year and y!=year:continue
        body+=f'<div class="batch" data-year="{y}"><h2>'+link(years[y],str(y)+' winners')+'</h2><div class="grid">'
        for name,title,country,route in sorted(records[y],key=lambda i:i[0].lower()):
            route={'provider':'Solution providers','implementer':'Implementers'}.get(route,route)
            profile=f"winners/{y}/"+re.sub('[^a-z0-9]+','-',name.lower()).strip('-')
            page(profile,html.escape(name),html.escape(title),block('Award record',[('Award year',str(y)),('Country',country)]+([('Route',route)] if route else [])+[('Recognition',html.escape(title))],cta(years[y],'View '+str(y)+' winners',W,'All winners')),'Winner · '+str(y),(W,'Winners'))
            body+=f'<article class="winner"><small>{country}</small><h3><a href="/{profile}/">{html.escape(name)}</a></h3><p>{html.escape(title)}</p><span>{route}</span></article>'
        body+='</div></div>'
    return '<section>'+bar+'<div class="tools"><label>Search results<input type="search" id="search" placeholder="Name, country or award"></label>'+('' if year else '<label>Cycle<select id="cycle"><option value="">All years</option>'+''.join(f'<option>{y}</option>' for y in years)+'</select></label>')+'<output id="count"></output></div>'+body+cta(C,'2027 categories',A,'About the award')+'</section>'
page(W,'Award winners','Explore four cycles of recognition. Each result reflects the category and country recorded in that edition.',archive(),'Results · 2023 to 2026')
for y,path in years.items():
    page(path,str(y)+' award winners','Browse the '+['first','second','third','fourth'][y-2023]+' cycle results by recipient, country or award. Recipients appear in alphabetical order.',archive(y),'Award archive',(W,'Winners'))
page(B,'What winners receive','Every 2027 winner receives ten benefits to document the award and share it with clients, colleagues and the public.',included+''.join(block(label,[benefits[n] for n in ns]) for label,ns in groups2027)+block('Optional service',[('Feedback report',feedback)],cta(C,'Find your category',E+'/#fees','Entry fees')))
rates=[('Early entry','$549','Submit and pay by 31 March 2027 at 23:59 GMT. Entries open on 1 January.'),('Standard entry','$599','From 1 April through 30 June 2027 at 23:59 GMT.'),('Additional project','$499','For each additional distinct project from the same organization. Complete a separate entry for each project.'),('Three-project package','$1,499','Total for three distinct projects from the same organization. Submit one application per project.')]
fees='<section id="fees"><p class="kicker">2027 · USD</p><h2>Entry fees</h2>'+rows([(name,'<b class="amount">'+price+'</b>'+note) for name,price,note in rates]+[('Payment policy','Joint entries carry one fee per project. All payments must be made online through the award website. Fees are non-refundable once paid. This preview cannot accept payments.'),('Optional feedback',feedback)])+cta(D,'Start a draft',T,'Review terms')+'</section>'
page(E,'How to enter','Choose one category and prepare five short answers in English. Support your claims with evidence.','<div class="years">'+link(E+'/#guide','Preparation')+link(E+'/#eligibility','Eligibility')+link(E+'/#fees','Entry fees')+link(E+'/#dates','Dates')+'</div>'+guide+fees+dates)
contact='<section><div class="split"><div><h2>Email the team</h2><a class="under" href="mailto:info@generativeaiawards.com">info@generativeaiawards.com</a><p class="muted">Please leave out confidential project details.</p></div><form id="mail"><label>Topic<select name="topic">'+''.join('<option>'+t+'</option>' for t in ['Category selection','Eligibility','Entry fees','Winners','Privacy','Other'])+'</select></label><label>Message<textarea name="message" rows="6" required maxlength="1400"></textarea></label><button class="primary">Open email app ↗</button><p class="muted">Review and send the message in your email app. This page does not send it automatically.</p></form></div></section>'
page(H,'Contact','Get help with category selection, participation, results or winner benefits.',contact,'Award team')
faq=[('Eligibility & categories',[('Can we enter a pilot?','Yes, if real users took part and you have results from the 24 months before the closing date. An idea alone is insufficient.'),('Can a supplier and client enter together?','Yes. Agree on a lead organization and one category. Describe each partner’s contribution and obtain approval for the evidence. One fee covers the joint entry.'),('Can we submit more than one project?','Yes. Each distinct project needs its own application and fee. Enter the same project only once.'),('Can a previous winner re-enter?','A previously recognized project needs material changes and new results.')]),('Preparing evidence',[('What language is required?','All entries must be submitted in English only.'),('How much can we write?','Use up to 750 words across five answers. The draft editor shows each word limit.'),('What evidence should we prepare?','Attach one PDF (maximum 30 MB). You may include external links in the PDF if needed. A short video link is optional. Remove personal data and mark confidential material.'),('Does saving a draft submit it?','No. Draft text saves in this browser. Download a copy to resume elsewhere. Reattach your files after reopening. The preview does not transmit applications or collect payment.')]),('Fees & benefits',[('What does it cost to enter?','Early entry costs $549 and standard entry costs $599. Each additional project costs $499. The three-project package costs $1,499 in total. All prices are in USD.'),('Are fees refundable?','No. Fees are non-refundable once paid. Payment is online only.'),('What do winners receive?',', '.join(t for t,_ in benefits[:-1])+' and '+benefits[-1][0]+'. '+link(B,'Explore winner benefits')+'.'),('Is a feedback report included?',feedback)]),('Deadlines & results',[('How do we qualify for early entry?','Submit and complete online payment by 31 March 2027 at 23:59 GMT. The final deadline is 30 June 2027 at 23:59 GMT.'),('Can several teams win in the same category?','Yes. Multiple entries can receive recognition. A category may also have no winner.'),('When are results announced?','Winners receive confidential notice on 8 September 2027. Results become public on 15 September 2027.')])]
page(F,'Frequently asked questions','Find answers about eligibility, evidence, payment and the announcement of results.','<section><label>Search questions<input type="search" id="question" placeholder="Try pilot, payment or results"></label><output id="matched"></output>'+''.join('<div class="batch"><h2>'+g+'</h2>'+''.join(f'<details class="decision"><summary>{q}</summary><p>{a}</p></details>' for q,a in pairs)+'</div>' for g,pairs in faq)+cta(H,'Contact the team',E,'Entry guide')+'</section>','Entry support')
page(T,'Terms & conditions','Draft for organizer review. Final terms must be confirmed before applications and payments open.',block('Participation terms',[('Eligibility','Innovative AI manages the award. Organizations worldwide may enter. The organizer and organizations under common control are excluded. See the '+link(E+'/#eligibility','eligibility requirements')+'.'),('Language & evidence','Submit in English only. Attach one PDF (maximum 30 MB). You may include external links in the PDF if needed.'),('Feedback report','A feedback report is an optional service costing $299 per project. It is separate from the entry fee and has no effect on judging.'),('Accuracy & rights','Enter one category per project. Confirm that you may share all materials and have permission from clients and partners. Misleading claims can lead to disqualification.'),('Fees & cancellation','Complete payment online by the relevant deadline. All fees are non-refundable once paid.'),('Assessment','Judges may request verification. A fee does not guarantee an award. Multiple projects or none may be recognized in a category. See the '+link(J,'judging process')+'.'),('Publication','Keep results confidential until the public announcement. Only approved names, summaries and authorized materials may be published.')],cta(H,'Contact the organizer',R,'Privacy policy')),'Draft · For review')
page(R,'Privacy policy','This notice describes the preview. The organizer must confirm the full privacy policy before collecting entries.',block('Using the preview',[('Entry drafts','Draft text and contact details are saved automatically in this browser on this device. Anyone using this browser profile may see them. Use sample data only. Clear the draft in the editor when finished. Selected files are temporary and excluded from saved drafts. Delete any downloads separately. The preview does not send entries to the award team.'),('Contact enquiries','Sending a message from your email app shares your email address and message with the team so they can respond.'),('Hosting & links','Hosting services may process technical request data. External services such as LinkedIn operate under their own privacy policies.'),('Before applications open','The final notice must describe who handles entry information, payment processing, retention periods, data transfers and privacy rights.'),('Privacy enquiries','Email <a href="mailto:info@generativeaiawards.com">info@generativeaiawards.com</a> about access, correction or deletion.')],cta(H,'Contact the team',T,'Terms & conditions')),'Draft · For review')
page('404','Page unavailable','Return to the award or find entry information.',cta('','Home',E,'Entry guide'),'404')
(out/'assessment-process').mkdir(exist_ok=True)
(out/'assessment-process/index.html').write_text(relativize('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=/award-criteria/#process"><title>Assessment process</title><a href="/award-criteria/#process">View the judging process</a></html>','assessment-process'))
questions=''
for i,(name,prompt) in enumerate(re.findall('<h3>(.*?)</h3><p>(.*?)</p>',part(83,87))):
    limit=[200,150,150,150,100][i]
    questions+=f'<div class="prompt"><div><span class="kicker">0{i+1} · {[35,20,15,20,10][i]} POINTS</span><h3>{name}</h3><p>{prompt}</p></div><label>{name}<textarea required rows="5" name="answer{i}" data-limit="{limit}"></textarea><output></output></label></div>'
assert questions.count('data-limit')==5
(out/'categories.js').write_text('const entryCategories='+json.dumps([(s,html.unescape(n)) for s,(n,_) in zip(slugs,cats)])+';')
page(D,'Prepare your entry','Applications open on 1 January 2027. Prepare one or more projects in English, then review the estimated fees.','<script src="/categories.js"></script>'+Path('form.html').read_text().replace('QUESTIONS',questions),'Private preview · Cycle five',(E,'How to enter'))
