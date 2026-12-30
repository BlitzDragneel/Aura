import re; s=open('fetch.py').read().replace('5m','1m').replace("data/{s}.csv","data/{s}_1m.csv").replace('300000','60000'); s=s[:s.index("load('spot'")]
exec(s); load('spot','PAXGUSDT',(2024,12)); load('futures/um','XAUUSDT',(2025,12))
