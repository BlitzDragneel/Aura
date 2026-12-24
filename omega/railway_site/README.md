# OMEGA site on Railway
`source.ts` is the readable source; `index.tsx` is the packed copy that runs (the same code without spare spaces). Railway starts a
short loader that fetches `index.tsx` at one exact commit, checks its fingerprint, keeps a copy on the volume and runs it.
It serves the app, the progress board and OMEGA Prime, records the market, and passes `/live` on to the Live API.
No secrets here: the owner's password and tokens are variables in Railway.
