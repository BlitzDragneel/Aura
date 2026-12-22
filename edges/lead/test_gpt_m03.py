import tempfile
import unittest
from pathlib import Path
from datetime import datetime, timedelta, timezone
from .gpt_m03 import run, NY, metrics


class TestForward(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root/'memory').mkdir()
        self.path = self.root/'memory/NAS100_bars.csv'
        self.day = '2026-12-21'
        self.write()

    def write(self, closes=(103,104), count=9):
        t = datetime.fromisoformat(self.day+'T09:30').replace(tzinfo=NY)
        rows = ['t,o,h,l,c']
        for i,p in enumerate([100,100,*closes,105,104,102,101,100][:count]):
            stamp = (t+timedelta(minutes=i*15)).astimezone(timezone.utc)
            rows.append(f'{stamp},{p},{p+1},{p-1},{p}')
        self.path.write_text('\n'.join(rows)+'\n')

    def at(self, t):
        now = datetime.fromisoformat(self.day+'T'+t).replace(tzinfo=NY)
        return run(self.root,now)['sessions'].get(self.day)

    def test_lock_settle_repeat_and_revision(self):
        self.write(count=4)
        self.assertIsNone(self.at('10:29'))
        a = self.at('10:30')
        self.assertEqual(a['side'],-1)
        self.write()
        self.assertEqual(a,self.at('11:44'))
        b = self.at('11:45')
        self.assertAlmostEqual(b['post_lock_bp'],10000*2/102)
        self.assertAlmostEqual(b['open_bp'],10000*5/105)
        self.assertEqual(b,self.at('12:00'))
        self.write((101,102))
        self.assertEqual(self.at('12:10')['status'],'quarantined')

    def test_missed(self):
        self.assertEqual(self.at('11:00')['status'],'missed')

    def test_flat(self):
        self.write((103,101))
        self.assertEqual(self.at('10:40')['side'],0)
        self.assertNotIn('open_bp',self.at('12:00'))

    def test_dst(self):
        self.day='2027-03-15'
        self.write((97,98))
        self.assertEqual(self.at('10:39')['side'],1)

    def test_gap(self):
        self.write(count=8)
        self.at('10:45')
        self.assertEqual(self.at('11:46')['status'],'locked')          # last bar is 10 minutes late, not missing
        self.assertEqual(self.at('12:30')['status'],'quarantined')
        lock = self.at('12:31')['locked']
        self.write()
        r = self.at('13:00')
        self.assertEqual((r['status'],r['locked']),('settled',lock))

    def test_late_data_cutoff_and_partial_revision(self):
        self.write(count=8); self.at('10:45'); self.at('12:31')
        text = self.path.read_text()
        self.write(); self.path.write_text(self.path.read_text().replace(',102,103,101,102\n',',102,104,101,102\n'))
        self.assertEqual(self.at('13:00')['status'],'quarantined')      # an outcome bar already seen was changed
        self.path.write_text(text); self.write()
        now = datetime.fromisoformat(self.day+'T12:00').replace(tzinfo=NY)+timedelta(days=1)
        self.assertEqual(run(self.root,now)['sessions'][self.day]['status'],'quarantined')

    def test_revised_stays_out(self):
        self.at('10:45'); self.at('12:00')
        self.path.write_text(self.path.read_text().replace(',100,101,99,100\n',',100,103,99,100\n'))
        self.assertEqual(self.at('12:31')['status'],'quarantined')
        self.assertEqual(self.at('13:00')['status'],'quarantined')

    def test_duplicates(self):
        self.path.write_text(self.path.read_text()+self.path.read_text().splitlines()[1]+'\n')
        self.assertIsNone(self.at('10:45'))

    def test_closed(self):
        self.day='2026-12-25'
        self.write()
        self.assertIsNone(self.at('12:00'))

    def test_week_control(self):
        r=metrics([('2026-12-21',dict(x=6)),('2026-12-28',dict(x=4))],'x')
        self.assertEqual((r['weeks'],r['t'],r['trend2'],r['net5']),(2,3,-7,0))
