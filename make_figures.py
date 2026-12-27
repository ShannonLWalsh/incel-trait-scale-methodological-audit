"""Generate figures from published aggregate inputs and qualitative crosswalk annotations."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from matplotlib.ticker import FixedLocator, FixedFormatter

ROOT = Path(__file__).parent
OUT = ROOT / 'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 10,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.labelcolor': '#202830', 'text.color': '#202830',
    'xtick.color': '#303b44', 'ytick.color': '#303b44',
    'savefig.facecolor': 'white', 'pdf.fonttype': 42,
    'svg.fonttype': 'none', 'svg.hashsalt': 'its-audit-1.0',
})
INK = '#202830'
MUTED = '#4d5a63'
BLUE = '#235a83'
RUST = '#9b421e'
LIGHT = '#e8eef2'

def save(fig, name):
    # Fixed dimensions preserve type size across the three export formats.
    fig.savefig(OUT / (name + '.png'), dpi=350)
    fig.savefig(OUT / (name + '.svg'), metadata={'Date': None})
    fig.savefig(OUT / (name + '.pdf'), metadata={
        'CreationDate': None, 'ModDate': None, 'Title': name,
        'Author': 'Shannon L. Walsh',
    })
    plt.close(fig)

# Scaptura & Boyle (2020), Table 3. Confidence intervals are conditional
# on the inferred OR-scale SE; delta-method approximation to log(OR) SE.
effects = [
    ('Weapon-related', 'Defeated', .87, .12),
    ('Weapon-related', 'Hateful', 2.16, .32),
    ('Rape-related', 'Defeated', .78, .13),
    ('Rape-related', 'Hateful', 1.99, .34),
]
fig = plt.figure(figsize=(6.55, 3.06))
ax = fig.add_axes([.29, .20, .43, .73])
labels = fig.add_axes([.01, .20, .275, .73]); labels.set_axis_off()
values = fig.add_axes([.745, .20, .245, .73]); values.set_axis_off()
ys = [3.65, 2.86, 1.25, .46]
for panel in (ax, labels, values):
    panel.set_ylim(-.12, 4.65)
ax.axvline(1, color='#7d858a', linestyle='--', linewidth=1.15, zorder=0)
labels.text(.0, 4.34, 'Weapon-related fantasy', weight='bold', fontsize=10)
labels.text(.0, 2.06, 'Rape-related fantasy', weight='bold', fontsize=10)
values.text(0, 4.34, 'OR (approx. 95% CI)', weight='bold', fontsize=9.6)
with (OUT/'forest_data.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['outcome','dimension','OR','SE_printed','CI_low_conditional','CI_high_conditional'])
    for (out, dim, v, se), y in zip(effects, ys):
        lo, hi = np.exp(np.log(v) + np.array([-1, 1]) * 1.96 * se / v)
        w.writerow([out, dim, v, se, lo, hi])
        color, shape = (BLUE, 'o') if dim == 'Defeated' else (RUST, 's')
        labels.text(.10, y, dim, va='center', color=INK)
        ax.errorbar(v, y, xerr=[[v-lo], [hi-v]], fmt=shape, color=color,
                    capsize=3.5, lw=1.8, ms=5.5, zorder=4)
        values.text(0, y, f'{v:.2f} ({lo:.2f}–{hi:.2f})', va='center', fontsize=10.4)
ax.set_xscale('log'); ax.set_xlim(.48, 3.15); ax.set_ylim(-.12, 4.65)
ax.xaxis.set_major_locator(FixedLocator([.5, .75, 1, 1.5, 2, 3]))
ax.xaxis.set_major_formatter(FixedFormatter(['0.5','0.75','1','1.5','2','3']))
ax.minorticks_off(); ax.set_yticks([])
ax.spines['left'].set_visible(False)
ax.tick_params(axis='x', labelsize=9.5, length=3)
ax.set_xlabel('Adjusted odds ratio (log scale)', labelpad=5, fontsize=10)
save(fig, '01_forest')

# Scaptura & Boyle (2020), Table 1, and Fontanesi et al. (2022), Table II.
# Descriptors alone are reproduced; not the questionnaire or response endpoints.
rows = [
    ('Defeated','Defeated','Failure',''),('Not confident','Defeated','Failure',''),
    ('Confused','Defeated','Failure',''),('Sad','Defeated','Failure','Depression'),
    ('Insecure','Defeated','Failure','Anxiety / distress'),('Fearful','Defeated','Failure','Anxiety'),
    ('Frustrated','Defeated','Failure',''),('Weak','Defeated','Failure',''),
    ('Rejected','Defeated','Outcasted',''),('Excluded','Defeated','Outcasted',''),
    ('Scorned','Defeated','Outcasted',''),('Shunned','Defeated','Outcasted',''),
    ('Unattractive','Defeated','Outcasted',''),('Paranoid','Hateful','Failure','Paranoia'),
    ('Hateful','Hateful','Enraged','Hostility'),('Resentful','Hateful','Enraged','Resentment'),
    ('Vengeful','Hateful','Enraged','Aggressive cognition'),('Enraged','Hateful','Enraged','Anger'),
    ('Violent','Hateful','Enraged','Aggressive cognition'),('Disgusted','Hateful','Removed',''),
]
assert len(rows) == 20 and sum(r[1] == 'Defeated' for r in rows) == 13
assert {k:sum(r[2] == k for r in rows) for k in ['Failure','Outcasted','Enraged','Removed']} == {'Failure':9,'Outcasted':5,'Enraged':5,'Removed':1}
with (OUT/'crosswalk_data.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['published_descriptor','original_dimension','italian_dimension','audit_semantic_flag'])
    w.writerows(rows)

fig = plt.figure(figsize=(6.55, 5.92))
ax = fig.add_axes([.015,.035,.97,.94])
ax.set_xlim(0, 10); ax.set_ylim(0, 22); ax.axis('off')
xs = [.12, 2.62, 4.94, 7.12]
for x, header in zip(xs, ['Descriptor','Original factor','Italian factor','Potential overlap']):
    ax.text(x, 21.05, header, fontsize=10, fontweight='bold', va='center')
ax.plot([0,10],[20.55,20.55], color=INK, lw=.9)
palette = {'Defeated':'#dfebf3','Hateful':'#f3e0d8','Failure':'#dfebf3','Outcasted':'#e4e9dc','Enraged':'#f3e0d8','Removed':'#e8ebee'}
for i,(desc,orig,it,flag) in enumerate(rows):
    y = 20.0-i
    if i % 2 == 0:
        ax.add_patch(Rectangle((0,y-.48),10,.96,color='#f7f8f9',lw=0))
    for x,label,width in [(xs[1],orig,2.1),(xs[2],it,2.0)]:
        ax.add_patch(Rectangle((x-.04,y-.37),width,.74,fc=palette[label],ec='none'))
        label_text = 'Failure*' if desc == 'Paranoid' and label == 'Failure' else label
        ax.text(x+.06,y,label_text,va='center',fontsize=10)
    ax.text(xs[0],y,desc,va='center',fontsize=10.2,fontweight='bold' if flag else 'normal')
    ax.text(xs[3],y,flag or '—',va='center',fontsize=9.6,color=RUST if flag else MUTED)
    if i == 12:
        ax.plot([0,10],[y-.50,y-.50],lw=.8,color='#80919b')
ax.text(.12,.06,'* Paranoid moves from Hateful to Failure; Disgusted is removed in the Italian version.',
        fontsize=8.7,color=MUTED,va='top',transform=ax.transData)
save(fig, '02_crosswalk')

# Counts from the individual reports. No arrows link reports or imply sample nesting.
# Approximate 2024 denominator calculated from the retained sample and reported exclusion percentage.
flow = [
    ('Scaptura (2019)',612,False,439,False,'White men interested\nin women','612 completed\nsurveys','439'),
    ('Scaptura & Boyle (2020)',612,False,541,False,'Heterosexual men','612 completed\nsurveys','541'),
    ('Fontanesi et al. (2022)',1316,False,892,False,'424 incomplete','1,316','892'),
    ('Fontanesi et al. (2024)',round(800/(1-.407)/10)*10,True,800,False,'40.7% incomplete','≈1,350*','800'),
    ('Sparks et al. (2024)',170,False,119,True,'Defeated: 123*\nHateful: 130*','170 recruited','119* (total)'),
]
with (OUT/'flow_data.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['source','initial_N','initial_inferred','analysis_N','analysis_inferred','scope_or_note'])
    for name,n,ninf,a,ainf,note,*_ in flow:w.writerow([name,n,ninf,a,ainf,note.replace('\n',' ' if name.startswith('Scaptura') else '; ')])

fig = plt.figure(figsize=(6.55,3.35))
ax = fig.add_axes([.012,.11,.976,.86]);ax.set_xlim(0,10);ax.set_ylim(0,6);ax.axis('off')
for x,h in [(.04,'Study'),(3.21,'Initial sample'),(5.87,'Analyzed'),(7.43,'Scope / notes')]:
    ax.text(x,5.63,h,weight='bold',fontsize=10)
for i,(name,_,__,___,____,note,initial,final) in enumerate(flow):
    y=4.94-i*.91
    ax.text(.04,y,name,va='center',fontsize=9.35)
    for x,val,width in [(3.18,initial,1.96),(5.84,final,1.41)]:
        ax.add_patch(FancyBboxPatch((x,y-.33),width,.66,boxstyle='round,pad=.02,rounding_size=.065',fc=LIGHT,ec='#aebec9',lw=.8))
        ax.text(x+width/2,y,val,ha='center',va='center',weight='bold',fontsize=9.3)
    ax.annotate('',xy=(5.78,y),xytext=(5.20,y),arrowprops={'arrowstyle':'->','color':MUTED,'lw':1.2})
    ax.text(7.43,y,note,va='center',fontsize=8.95,color=MUTED,linespacing=1.2)
ax.plot([.04,9.98],[3.58,3.58],ls=':',color='#89949b')
ax.plot([.04,9.98],[1.76,1.76],ls=':',color='#89949b')
ax.text(.04,.44,'* Inferred from the reported exclusion percentage or ANOVA degrees of freedom.',
        fontsize=8.8,color=MUTED)
ax.text(.04,.06,'No links between reports are asserted; sample overlap remains uncertain.',
        fontsize=8.8,color=MUTED)
save(fig, '03_flow')
