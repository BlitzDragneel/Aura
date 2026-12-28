"""Verify exact cross-market event clocks; only derived QC, no outcome."""
from hl_book_qc import *
def main():
    out={}
    for d in ['20240603','20250603','20260603']:
        ts={}
        for c in ['BTC','ETH']:
            rows=[json.loads(s) for s in decode(Path(d+'_'+c+'.lz4').read_bytes()).splitlines()]
            ts[c]=[r['raw']['data']['time'] for r in rows]
        b,e=ts['BTC'],ts['ETH']
        out[d]={'same_event_timestamp_sets':set(b)==set(e),'same_ordered_event_sequence':b==e,'n':len(b),'shared_max_gap_ms':max(y-x for x,y in zip(b,b[1:])) if b==e else None}
    q=Path('hl_book_qc_20261228.json')
    r=json.loads(q.read_text());r['cross_coin_event_clock_qc']=out;r['schema_sources']={'manifest':json.loads(Path('manifest_receipt.json').read_text()),'athena_template':json.loads(Path('schema_receipt.json').read_text())}
    q.write_text(json.dumps(r,indent=2)+'\n')
if __name__=='__main__':main()
