"""Bounded source acquisition, same public form as prior study."""
import pathlib as P, json, concurrent.futures, os
exec(P.Path('../acquire.py').read_text().split('with concurrent.futures.ThreadPoolExecutor')[0])
root=P.Path.cwd()
plan=json.loads((root/'cost_gate_windows.json').read_text())
for period,windows in plan['periods'].items():
    os.chdir(root/period)
    jobs=[(s.lower(),int(m[:4]),int(m[4:])) for s in plan['assets'] for m in windows[:2]]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        res=list(pool.map(acquire,jobs))
    P.Path('source_manifest.json').write_text(json.dumps(res,indent=2))
