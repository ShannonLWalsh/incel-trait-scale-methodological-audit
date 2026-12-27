"""Non-destructive checks on regenerated numerical outputs and figure assets."""
from pathlib import Path
import csv, math, unittest
P=Path(__file__).parent
def rows(filename):
    with (P/filename).open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
class PackageChecks(unittest.TestCase):
    def test_se_audit(self):
        r=rows('se_audit.csv');self.assertEqual(len(r),52)
        self.assertEqual(sum(x['OR_scale_compatible']=='True' for x in r),52)
        self.assertEqual(sum(x['log_scale_compatible']=='True' for x in r),42)
        stars=[x for x in r if int(x['stars'])>0]
        self.assertEqual((len(stars),sum(x['log_scale_compatible']=='True' for x in stars)),(12,2))
    def test_sparks(self):
        r=rows('sparks_results.csv');self.assertEqual(len(r),6)
        for x in r:
            self.assertAlmostEqual(float(x['status_full_R2'])-float(x['status_base_R2']),float(x['increment']),places=12)
        self.assertAlmostEqual(float(next(x for x in r if x['model']=='eleven')['group_adjusted_ITS_R2']),.728,places=3)
    def test_signed(self):
        r=rows('signed_sensitivity.csv');self.assertEqual(len(r),12)
        self.assertEqual({float(x['ITS_eta2']) for x in r},{.382,.306})
        self.assertTrue(all(float(x['min_conditional_eigen'])>0 for x in r))
        for x in r:
            self.assertAlmostEqual(float(x['full_R2'])-float(x['base_R2']),float(x['increment']),places=12)
    def test_taufiq(self):
        r=rows('taufiq_regression.csv');self.assertEqual(len(r),2)
        for x,b in zip(r,[.108,.159]):self.assertAlmostEqual(float(x['beta']),b,places=3)
    def test_crosswalk(self):
        r=rows('figures/crosswalk_data.csv');self.assertEqual(len(r),20)
        self.assertEqual(len({x['published_descriptor'] for x in r}),20)
        for dim,n in [('Failure',9),('Outcasted',5),('Enraged',5),('Removed',1)]:
            self.assertEqual(sum(x['italian_dimension']==dim for x in r),n)
        self.assertEqual(next(x for x in r if x['published_descriptor']=='Paranoid')['italian_dimension'],'Failure')
    def test_forest(self):
        r=rows('figures/forest_data.csv');self.assertEqual(len(r),4)
        self.assertEqual([float(x['OR']) for x in r],[.87,2.16,.78,1.99])
        for x in r:
            v,se=float(x['OR']),float(x['SE_printed'])
            self.assertAlmostEqual(float(x['CI_low_conditional']),math.exp(math.log(v)-1.96*se/v),places=12)
            self.assertAlmostEqual(float(x['CI_high_conditional']),math.exp(math.log(v)+1.96*se/v),places=12)
    def test_assets(self):
        for name in ('01_forest','02_crosswalk','03_flow'):
            for ext in ('.png','.svg','.pdf'):
                p=P/'figures'/(name+ext)
                self.assertTrue(p.is_file() and p.stat().st_size>100)
            self.assertTrue((P/'figures'/(name+'.pdf')).read_bytes().startswith(b'%PDF-'))
        for name in ('manuscript.md','working_paper.pdf','technical_supplement.md','technical_supplement.pdf','render.py','release_metadata.md'):
            self.assertFalse((P/name).exists())
    def test_flow(self):
        r=rows('figures/flow_data.csv')
        self.assertEqual(len(r),5)
        self.assertEqual([int(x['initial_N']) for x in r],[612,612,1316,1350,170])
        self.assertEqual([int(x['analysis_N']) for x in r],[439,541,892,800,119])
        self.assertEqual([x['analysis_inferred'] for x in r],['False','False','False','False','True'])
        self.assertEqual([x['initial_inferred'] for x in r],['False','False','False','True','False'])
    def test_income_and_starred_log(self):
        s=(P/'verification.txt').read_text()
        line=next(x for x in s.splitlines() if x.startswith('Income mean absolute percentage-point difference'))
        a,b=map(float,line.split()[-2:]);self.assertAlmostEqual(a,6.11363636,places=7);self.assertAlmostEqual(b,.39181818,places=7)
        self.assertIn('Starred compatibility log / OR 2 12',s)
if __name__=='__main__':unittest.main(verbosity=2)
