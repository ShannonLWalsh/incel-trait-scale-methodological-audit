import numpy as np
import csv
from pathlib import Path
from scipy.stats import t
P=Path(__file__).parent
# Sparks Table 6, in published order. Tables 2,3,5 and results text: partial eta squared.
names=['ITS','Fear single','Depression','Anxiety','Self-esteem','Secure attachment','Anxious attachment','Avoidant attachment','Mate value','Sexual entitlement','Externalization','Rumination','Social support','Loneliness']
rows=[[1],[.691,1],[.708,.448,1],[.609,.439,.564,1],[-.745,-.610,-.528,-.535,1],[-.750,-.670,-.532,-.371,.606,1],[.301,.487,.189,.357,-.389,-.232,1],[.369,.237,.267,.245,-.277,-.256,-.083,1],[-.746,-.581,-.545,-.359,.616,.701,-.184,-.312,1],[.180,.162,.044,.059,-.056,-.134,.115,.125,-.095,1],[-.102,-.236,-.186,-.096,.278,.258,-.109,.041,.245,.276,1],[.668,.591,.484,.599,-.685,-.482,.410,.208,-.424,.027,-.125,1],[-.645,-.522,-.492,-.325,.501,.709,-.163,-.329,.586,-.192,.225,-.400,1],[.708,.582,.617,.450,-.583,-.746,.347,.270,-.569,.111,-.197,.538,-.684,1]]
R=np.eye(14)
for i,row in enumerate(rows): R[i,:i+1]=row;R[:i+1,i]=row
eta=np.array([.382,.371,.201,.079,.224,.488,.047,.117,.528,.056,.035,.151,.304,.336]); signs=np.array([1,1,1,1,-1,-1,1,1,-1,1,-1,1,-1,1]);g=signs*np.sqrt(eta); C=R-np.outer(g,g)
models={'distress':[2,3],'five':[2,3,4,8,13],'eleven':[1,2,3,4,5,6,7,8,11,12,13],'thirteen':list(range(1,14)),'mate':[8],'mate_secure':[8,5]}
def q(A,b): return float(b@np.linalg.solve(A,b))
assert np.linalg.eigvalsh(C)[0]>0
with (P/'sparks_results.csv').open('w', newline='', encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['model','pooled_ITS_R2','group_adjusted_ITS_R2','status_base_R2','status_full_R2','increment'])
 for name,ids in models.items():
  idx=ids+[0];base=q(R[np.ix_(ids,ids)],g[ids]);full=q(R[np.ix_(idx,idx)],g[idx]);vals=[q(R[np.ix_(ids,ids)],R[ids,0]),q(C[np.ix_(ids,ids)],C[ids,0])/C[0,0],base,full,full-base];w.writerow([name,*vals]);print(name,*[round(x,6) for x in vals]);assert full>=base-1e-10
print('min conditional eigen',np.linalg.eigvalsh(C)[0]);print('adjusted depression correlation',C[0,2]/np.sqrt(C[0,0]*C[2,2]))
print('Sparks min d',2*np.sqrt(72.331/119),'SD ceiling',228.93+122.10,'implied r',(403.44**2-228.93**2-122.10**2)/(2*228.93*122.10))
for n in [39,40]:
 m=119-n;sp2=(1219.08-690.06)**2*n*m/119/72.331;print('hypothetical SD',n,np.sqrt((117*sp2-(n-1)*315.61**2)/(m-1)))
# Scaptura & Boyle Table 3, OR-scale SE interpretation.
for label,OR,se in [('Defeated weapon',.87,.12),('Hateful weapon',2.16,.32),('Defeated rape',.78,.13),('Hateful rape',1.99,.34)]: print(label,OR,np.exp(np.log(OR)+np.array([-1,1])*1.96*se/OR))
# Fontanesi 2022 Table III, raw-score alpha assumption.
sds=[[2.33,2.17,2.40,2.18,2.20,2.30,1.87,1.94,1.91],[1.84,2.15,2.02,1.64,2.23],[2.27,2.18,2.24,2.14,1.90]]
a=np.array([.887,.810,.712]);k=np.array([9,5,5]);iv=np.array([np.sum(np.square(s)) for s in sds]);v=iv/(1-a*(k-1)/k);S=np.outer(np.sqrt(v),np.sqrt(v))*np.array([[1,.666,.160],[.666,1,.295],[.160,.295,1]])
print('Italian alpha',19/18*(1-iv.sum()/S.sum()),'allocation',S.sum(axis=1)/S.sum(),'subscale-total',S.sum(axis=1)/np.sqrt(v*S.sum()),'RMSEA',np.sqrt(5.375/891))
# Fernandez Table 2, LHA model: N=410, 11 predictors, t=4.87.
print('Fernandez partial r',4.87/np.sqrt(4.87**2+410-11-1))
# Signed coefficient and conflicting ITS effect-size sensitivity.
with (P/'signed_sensitivity.csv').open('w', newline='', encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['ITS_eta2','model','beta_ITS','base_R2','full_R2','increment','min_conditional_eigen'])
 for e in [.382,.306]:
  gg=g.copy();gg[0]=np.sqrt(e);mine=np.linalg.eigvalsh(R-np.outer(gg,gg))[0];assert mine>0
  for name,ids in models.items():
   idx=ids+[0];A=R[np.ix_(idx,idx)];beta=np.linalg.solve(A,gg[idx])[-1];base=q(R[np.ix_(ids,ids)],gg[ids]);full=q(A,gg[idx]);w.writerow([e,name,beta,base,full,full-base,mine]);print('signed',e,name,beta,full-base)
# Fontanesi 2024 Tables 3–6, conditional common N and additive scoring.
for step,(k,r2,reported) in enumerate(zip([3,6,8,12],[.013,.148,.150,.163],[3.41,40.42,39.18,39.33]),1): print('Enraged F',step,reported,(r2/k)/((1-r2)/(800-k-1)))
for i,(total,failure,outcast,enraged) in enumerate(zip([-6.72,-7.32,-5.80,-3.21],[-7.03,-7.07,-5.17,-2.18],[-4.33,-4.43,-3.84,-2.15],[-.15,-.32,-.31,-.23]),1): print('partner additivity',i,total,failure+outcast+enraged,total-failure-outcast-enraged)
# Scaptura Table 3: printed OR, SE and star count, all 52 entries.
from scipy.stats import norm
from itertools import product
rows52=[[(1.43,.15,2),(1.22,.14,0),(1.48,.19,2),(1.30,.17,1)],[(1.08,.15,0),(1.03,.14,0),(1.27,.21,0),(1.25,.21,0)],[(.87,.12,0),(.78,.13,0)],[(2.16,.32,3),(1.99,.34,3)],[(.81,.18,0),(.76,.17,0),(.89,.23,0),(.84,.22,0)],[(1.02,.03,0),(1.02,.03,0),(1.04,.03,0),(1.04,.04,0)],[(1.05,.06,0),(1.05,.07,0),(1.10,.08,0),(1.09,.08,0)],[(1.01,.04,0),(1.,.04,0),(1.05,.05,0),(1.06,.05,0)],[(1.02,.07,0),(1.,.07,0),(.92,.08,0),(.90,.08,0)],[(1.06,.17,0),(1.09,.18,0),(.99,.18,0),(1.,.19,0)],[(1.12,.08,0),(1.10,.08,0),(1.12,.10,0),(1.08,.09,0)],[(1.13,.09,0),(1.11,.09,0),(1.27,.12,1),(1.28,.12,1)],[(1.01,.11,0),(1.16,.14,0),(1.20,.16,0),(1.36,.20,1)],[(1.52,.21,2),(1.41,.20,1),(1.56,.26,2),(1.43,.24,1)]]
entries=[x for row in rows52 for x in row];assert len(entries)==52
with (P/'se_audit.csv').open('w', newline='', encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['entry','OR','SE','stars','log_scale_compatible','OR_scale_compatible'])
 counts=[0,0]
 for i,(o,s,stars) in enumerate(entries,1):
  flags=[]
  for scale in [False,True]:
   z=[abs(np.log(oo))*(oo if scale else 1)/ss for oo,ss in product([o-.005,o+.005],[s-.005,s+.005])];zmin=0 if o-.005<=1<=o+.005 else min(z);lo,hi=2*norm.sf(max(z)),2*norm.sf(zmin);bounds=[(0.05,1),(.01,.05),(.001,.01),(0,.001)][stars];ok=lo<=bounds[1] and hi>=bounds[0];flags.append(ok)
  counts=[a+int(b) for a,b in zip(counts,flags)];w.writerow([i,o,s,stars,*flags])
 print('SE rounding compatibility log / OR',counts)
# Taufiq Table 3: common N, rounded aggregate correlations.
from scipy.stats import f as fdist
rr=np.array([.189,.214]); XX=np.array([[1,.510],[.510,1]]); n=190; df=n-3
bb=np.linalg.solve(XX,rr); r2=rr@bb; ss=np.sqrt((1-r2)/df*np.diag(np.linalg.inv(XX))); pp=2*t.sf(abs(bb/ss),df)
assert np.linalg.eigvalsh(np.block([[np.ones((1,1)),rr[None,:]],[rr[:,None],XX]]))[0]>0
with (P/'taufiq_regression.csv').open('w', newline='', encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['predictor','r','beta','p','ci_low','ci_high']);
 for name,r,b,s,p in zip(['rejection','attachment'],rr,bb,ss,pp): w.writerow([name,r,b,p,b-t.ppf(.975,df)*s,b+t.ppf(.975,df)*s])
print('Taufiq R2',r2,'adjusted',1-(1-r2)*(n-1)/df,'F',r2/2/((1-r2)/df),'p',fdist.sf(r2/2/((1-r2)/df),2,df),'unique',r2-rr[::-1]**2)
print('Italian nesting required mean',(892*34.63-800*28.78)/92,'rounding lower',(892*(34.63-.045)-800*(28.78+.005))/92)
print('Partner implied SD',np.array([.19,.24,.27,.01])*np.array([23.84,14.47,7.098,7.06])/np.array([6.72,7.03,4.33,.15]))
print('Partner binary and ordinal SD',np.std(np.repeat([0,1],[326,474]),ddof=1),np.std(np.repeat([0,1,2],[326,381,93]),ddof=1))
print('Group adjusted correlations',C[0,[2,5,8]]/np.sqrt(C[0,0]*C.diagonal()[[2,5,8]]))
with (P/'se_audit.csv').open(newline='',encoding='utf-8') as f:
 starred=[x for x in csv.DictReader(f) if int(x['stars'])>0]
print('Starred audit',starred)
# Income table diagnostic: published percentages, ascending category order.
thesis=np.array([15.49,5.47,11.39,17.31,11.39,12.07,7.06,4.78,1.82,4.33,8.88])
article=np.array([9,4,2,6,7,12,11,17,12,6,15])
print('Income mean absolute percentage-point difference, printed / reversed',np.mean(abs(thesis-article)),np.mean(abs(thesis-article[::-1])))
print('Starred compatibility log / OR',sum(x['log_scale_compatible']=='True' for x in starred),sum(x['OR_scale_compatible']=='True' for x in starred))
