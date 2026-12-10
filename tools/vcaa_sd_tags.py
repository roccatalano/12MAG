# Tags each row of tools/vcaa_current_index.csv to one Study Design content dot point (column sd).
# Default per Cambridge subchapter (BASE), keyword rules (rule), then hand overrides by row index (OV). Built 10 Dec 2026.
import csv,re,json,sys
SRC='/home/user/12MAG/tools/vcaa_current_index.csv'
r=list(csv.DictReader(open(SRC)))
BASE={'1A':'DA-1.1','1B':'DA-1.2','1C':'DA-1.3','1D':'DA-1.3','1E':'DA-1.3','1F':'DA-1.5','1G':'DA-1.5','1H':'DA-1.6','1I':'DA-1.4',
'2A':'DA-2.1','2B':'DA-2.2','2C':'DA-2.3','2D':'DA-2.4','2E':'DA-2.4','2F':'DA-2.6','2G':'DA-3.7','2H':'DA-2.7','2I':'DA-2.5',
'3A':'DA-3.1','3B':'DA-3.6','3C':'DA-3.8','4A':'DA-3.9','4B':'DA-3.9','4C':'DA-3.9','4D':'DA-3.9',
'5A':'DA-4.1','5B':'DA-4.2','5C':'DA-4.3','5D':'DA-4.4','5E':'DA-4.5',
'7A':'RF-1.1','7B':'RF-1.2','7C':'RF-1.3','7D':'RF-1.2','7E':'RF-1.3','7F':'RF-2.3','8A':'RF-1.1','8B':'RF-3.1','8C':'RF-3.2','8D':'RF-4.3',
'8E':'RF-3.3','8F':'RF-3.3','8G':'RF-3.3','8H':'RF-3.3','8I':'RF-4.4',
'10A':'MX-1.1','10B':'MX-1.3','10C':'MX-1.1','10D':'MX-1.1','10E':'MX-1.2','10F':'MX-1.4','10G':'MX-1.5',
'11A':'MX-2.3','11B':'MX-2.3','11C':'MX-2.1','11D':'MX-2.4','11E':'MX-2.1',
'13A':'NW-1.1','13B':'NW-1.2','13C':'NW-2.1','13D':'NW-5.1','13E':'NW-5.1','13F':'NW-3.2',
'14A':'NW-4.2','14B':'NW-6.2','14C':'NW-7.1','14D':'NW-7.3','14E':'NW-7.4'}
def rule(x):
    s=x['subchapter'];t=x['stem_end'].lower();b=BASE[s]
    has=lambda *w:any(k in t for k in w)
    if s=='3A':
        if has('draw','fit the calculated'): return 'DA-3.4'
        if has('pearson'): return 'DA-2.6'
    if s=='3B':
        if has('interpret','complete the following sentence','is associated with','predicted increase'): return 'DA-3.5'
        if has('slope of this least squares','calculate the mean'): return 'DA-3.1'
    if s in('4A','4B','4C') and has('predict','using this equation','the age, in years'): return 'DA-3.10'
    if s=='2A' and has('equation','least squares'): return 'DA-3.3'
    if s=='2G' and has('correlation coefficient r','pearson'): return 'DA-2.6'
    if s=='7B' and has('invested','interest'): return 'RF-2.1'
    if s=='7C' and has('simple interest'): return 'RF-2.1'
    if s in('7D',) and has('interest'): return 'RF-2.2'
    if s=='7D' and has('for both options'): return 'RF-1.3'
    if s=='7E' and has('invest','interest','balance'): return 'RF-2.4'
    if s=='8A' and has('single recurrence relation'): return 'RF-5.1'
    ann=has('annuity','receive','payment rounded','perpetuity')
    if s=='8B' and ann: return 'RF-4.1'
    if s=='8C' and ann: return 'RF-4.2'
    if s in('8E','8F','8G'):
        if ann: return 'RF-4.3'
        if has('invest','balance of $14 000','added an extra','into the account'): return 'RF-5.3'
    if s=='10F' and has('communicat','talk','flight','route','pathway','message','direct'): return 'MX-1.5'
    if s=='10A' and has('rule'): return 'MX-1.3'
    if s in('11A','11B','11C') and has('long term','long run','steady','equilibrium'): return 'MX-2.2'
    if s=='13C':
        if has('eulerian','euler','degrees of the vertices','repeated edges','roads twice'): return 'NW-2.2'
        if has('hamilton','once only','exactly once','each attraction once','each of the other locations once','visit all the landmarks','visit twice','all other locations exactly once'): return 'NW-2.3'
        if has('bridge'): return 'NW-2.1'
    if s in('13D','13E') and has('dijkstra'): return 'NW-5.2'
    if s=='13F':
        if has('minimum cost to link','minimum length of cable'): return 'NW-3.3'
        if has('a tree contains','path.','spanning tree below') or ('minimum' not in t): return 'NW-3.1'
    if s=='14A' and not has('cut','maximum','largest increase','maximum increase'): return 'NW-4.1'
    if s=='14B' and has('bipartite','which friend','how many attractions','list the names','must complete two','not possible'): return 'NW-6.1'
    if s=='14D' and has('earliest start','latest start','latest starting'): return 'NW-7.2'
    if s=='14D' and has('immediate predecessor'): return 'NW-7.1'
    return b
# manual overrides by row index after reading stems
OV={277:'NW-4.2',486:'RF-1.3',196:'DA-3.6',612:'DA-3.1',149:'DA-3.1',336:'DA-3.5',611:'DA-3.5',614:'DA-3.5',107:'DA-3.9',198:'DA-3.10',
    621:'RF-2.1',248:'RF-1.3',249:'RF-1.3',578:'RF-2.2',116:'RF-1.3',117:'RF-1.1',
    443:'RF-3.1',488:'RF-4.1',623:'RF-4.1',624:'RF-4.1',625:'RF-4.1',535:'RF-4.1',536:'RF-4.1',
    63:'RF-4.2',64:'RF-4.2',344:'RF-4.2',345:'RF-4.2',208:'RF-3.2',533:'RF-3.2',581:'RF-3.2',
    118:'RF-4.3',255:'RF-4.3',256:'RF-4.3',347:'RF-4.3',398:'RF-4.3',534:'RF-4.3',626:'RF-4.3',579:'RF-4.3',
    350:'RF-5.3',396:'RF-5.3',119:'RF-5.3',
    32:'NW-3.1',502:'NW-3.1',459:'NW-3.1',
    366:'NW-2.2',180:'NW-2.2',461:'NW-2.2',90:'NW-2.2',89:'NW-2.3',178:'NW-2.3',179:'NW-2.3',644:'NW-2.3',645:'NW-2.3',272:'NW-2.3',273:'NW-2.3',363:'NW-2.3',364:'NW-2.3',458:'NW-2.3',548:'NW-2.3',549:'NW-2.3',550:'NW-2.3',
    134:'NW-5.1',181:'NW-2.3',462:'NW-5.1',
    130:'NW-3.3',222:'NW-3.3',
    33:'NW-6.1',175:'NW-6.1',176:'NW-6.1',177:'NW-6.1',315:'NW-6.1',500:'NW-6.1',
    135:'NW-7.1',182:'NW-7.1',183:'NW-7.3',322:'NW-7.3',281:'NW-7.3',597:'NW-7.3',
    105:'DA-3.7',338:'DA-3.7',
    123:'MX-1.4',125:'MX-1.4',215:'MX-1.4',312:'MX-1.4',399:'MX-1.4',453:'MX-1.4',454:'MX-1.4',455:'MX-1.4',495:'MX-1.4',585:'MX-1.4',634:'MX-1.4',635:'MX-1.4',25:'MX-1.4',77:'MX-1.4',78:'MX-1.4',
    79:'MX-1.5',80:'MX-1.5',81:'MX-1.5',163:'MX-1.5',164:'MX-1.5',165:'MX-1.5',357:'MX-1.5',358:'MX-1.5',402:'MX-1.5',632:'MX-1.5',633:'MX-1.5'}
out=[]
for i,x in enumerate(r):
    out.append(OV.get(i) or rule(x))
json.dump(out,open('/tmp/tag/tags.json','w'))
if len(sys.argv)>1:
    for i,x in enumerate(r):
        if x['subchapter'] in sys.argv[1:]: print(i,x['subchapter'],out[i],'|',x['stem_end'][-110:])
