// official dates, from trading-research/markets/CALENDAR.csv (made by its scripts/make_calendar.py). refresh monthly
export const CALENDAR = `utc,market,event,status,source,trinidad,type,note
2026-12-24,ALL,"Christmas Eve: US markets close early, thin trading",official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2026-12-24 23:30,JPY,Tokyo inflation (December),official,stat.go.jp,Thu 24 Dec 2026 07:30 PM,inflation,"Date official, usual time"
2026-12-25,ALL,"Christmas Day: stocks, gold and currencies closed",official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2026-12-27 23:50,JPY,"Bank of Japan summary of opinions, 17-18 December",official,boj.or.jp,Sun 27 Dec 2026 07:50 PM,minutes,"Date official, usual time"
2026-12-28,GBP,London closed (Boxing Day holiday),official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2026-12-30 19:00,USD,Fed minutes of the 8-9 December meeting,official,federalreserve.gov,Wed 30 Dec 2026 03:00 PM,minutes,
2026-12-31 01:30,AUD NZD CNY,China factory and services surveys (December),expected,"Bigdata.com, litefinance.org",Wed 30 Dec 2026 09:30 PM,other,
2026-12-31,ALL,New Year's Eve: thin trading,official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-01-01,GBP,UK household energy price cap rises,official,read at fxstreet.com,all day,policy,
2027-01-01,CAD USD,"US threat to raise tariffs on Canadian cars, trucks and parts to 50%. No order signed as of 22 December",expected,"globalnews.ca, 22 Dec 2026",all day,policy,
2027-01-01,ALL,"New Year's Day: stocks, gold and currencies closed",official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-01-05 07:30,CHF,Swiss inflation (December),official,bfs.admin.ch,Tue 05 Jan 2027 03:30 AM,inflation,
2027-01-05 13:00,EUR,"German inflation, first estimate (December)",expected,Bigdata.com,Tue 05 Jan 2027 09:00 AM,inflation,
2027-01-05 15:00,USD,"US factory survey, ISM (December)",expected,"financecalendar.com, Bigdata.com",Tue 05 Jan 2027 11:00 AM,other,
2027-01-05 15:00,USD,US job openings,official,bls.gov,Tue 05 Jan 2027 11:00 AM,other,
2027-01-06 00:30,AUD,Australia inflation (November),official,abs.gov.au,Tue 05 Jan 2027 08:30 PM,inflation,
2027-01-06 10:00,EUR,"Euro area inflation, first estimate (December)",official,"Eurostat, read at financecalendar.com",Wed 06 Jan 2027 06:00 AM,inflation,
2027-01-07 08:30,CHF,Swiss National Bank discussion summary,official,snb.ch,Thu 07 Jan 2027 04:30 AM,minutes,
2027-01-07 15:00,USD,"US services survey, ISM (December)",expected,Bigdata.com,Thu 07 Jan 2027 11:00 AM,other,
2027-01-08 13:30,CAD,Canada jobs (December),official,statcan.gc.ca,Fri 08 Jan 2027 09:30 AM,jobs,"Date official, usual time"
2027-01-08 13:30,USD,US jobs report (December),official,bls.gov,Fri 08 Jan 2027 09:30 AM,jobs,
2027-01-09,AUD NZD CNY USD,US exclusions from China tariffs (178 items) and the shipping-fee pause end,official,wiley.law tariff tracker,all day,policy,
2027-01-10,AUD NZD CNY USD Gold,US-China trade truce ends unless extended. Both sides say it will be; no new date published by 21 December,official,china-briefing.com,all day,policy,
2027-01-13 13:30,USD,"US inflation, CPI (December)",official,bls.gov,Wed 13 Jan 2027 09:30 AM,inflation,
2027-01-14 13:30,USD,US producer prices (December),official,bls.gov,Thu 14 Jan 2027 09:30 AM,other,
2027-01-15 07:00,GBP,UK growth (November),expected,Bigdata.com,Fri 15 Jan 2027 03:00 AM,growth,
2027-01-15 13:30,USD,US retail sales (December),official,whitehouse.gov release schedule,Fri 15 Jan 2027 09:30 AM,other,
2027-01-18 02:00,AUD NZD CNY,"China growth, 4th quarter",expected,Bigdata.com,Sun 17 Jan 2027 10:00 PM,growth,
2027-01-18 13:30,CAD,Canada inflation (December),official,statcan.gc.ca,Mon 18 Jan 2027 09:30 AM,inflation,"Date official, usual time"
2027-01-18 16:30,CAD,Bank of Canada business survey,official,bankofcanada.ca,Mon 18 Jan 2027 12:30 PM,other,
2027-01-18,USD Gold Silver,US holiday (Martin Luther King Day): thin,official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-01-19 07:00,GBP,UK jobs and pay,official,ons.gov.uk,Tue 19 Jan 2027 03:00 AM,jobs,
2027-01-20 07:00,GBP,UK inflation (December),official,ons.gov.uk,Wed 20 Jan 2027 03:00 AM,inflation,
2027-01-21 00:30,AUD,Australia jobs (December),official,abs.gov.au,Wed 20 Jan 2027 08:30 PM,jobs,
2027-01-21 23:30,JPY,Japan inflation (December),official,stat.go.jp,Thu 21 Jan 2027 07:30 PM,inflation,"Date official, usual time"
2027-01-22 03:00,JPY,Bank of Japan rate decision with outlook report,official,boj.or.jp,Thu 21 Jan 2027 11:00 PM,rate decision,Date official. No fixed hour: usually 11:30 AM to 1 PM in Tokyo
2027-01-25,CNY USD AUD NZD,US hearing begins on proposed extra tariffs of up to 20% on Chinese goods,expected,admiralmarkets.com,all day,policy,
2027-01-26 21:45,NZD,"New Zealand inflation, 4th quarter",expected,"narwhalapi.com, from the Stats NZ calendar in October",Tue 26 Jan 2027 05:45 PM,inflation,Bigdata.com lists 20 January instead. Stats NZ page could not be read: check nearer the time
2027-01-27 00:30,AUD,"Australia inflation (December, with the quarter)",official,abs.gov.au,Tue 26 Jan 2027 08:30 PM,inflation,
2027-01-27 14:45,CAD,Bank of Canada rate decision with full report,official,bankofcanada.ca,Wed 27 Jan 2027 10:45 AM,rate decision,
2027-01-27 19:00,USD,Fed rate decision,official,federalreserve.gov,Wed 27 Jan 2027 03:00 PM,rate decision,The Fed calls dates tentative until the meeting before
2027-01-28 13:30,USD,"US growth, 4th quarter, and PCE inflation (December)",official,bea.gov,Thu 28 Jan 2027 09:30 AM,growth,
2027-01-28 23:30,JPY,Tokyo inflation (January),official,stat.go.jp,Thu 28 Jan 2027 07:30 PM,inflation,"Date official, usual time"
2027-01-29 10:00,EUR,"Euro area growth, 4th quarter",official,"Eurostat, read at financecalendar.com",Fri 29 Jan 2027 06:00 AM,growth,
2027-01-29 13:30,USD,"US pay costs, 4th quarter",official,bls.gov,Fri 29 Jan 2027 09:30 AM,other,
2027-01-29 13:30,CAD,Canada growth (November),official,statcan.gc.ca,Fri 29 Jan 2027 09:30 AM,growth,"Date official, usual time"
2027-01-31 01:30,AUD NZD CNY,China factory and services surveys (January),expected,Bigdata.com,Sat 30 Jan 2027 09:30 PM,other,
2027-01-31 23:50,JPY,"Bank of Japan summary of opinions, January",official,boj.or.jp,Sun 31 Jan 2027 07:50 PM,minutes,"Date official, usual time"
2027-02-01 15:00,USD,"US factory survey, ISM (January)",expected,Bigdata.com,Mon 01 Feb 2027 11:00 AM,other,
2027-02-02 10:00,EUR,"Euro area inflation, first estimate (January)",official,ecb.europa.eu statistics calendar,Tue 02 Feb 2027 06:00 AM,inflation,"Date official, Eurostat usual time"
2027-02-02 15:00,USD,US job openings,official,bls.gov,Tue 02 Feb 2027 11:00 AM,other,
2027-02-02 21:45,NZD,"New Zealand jobs, 4th quarter",expected,Bigdata.com,Tue 02 Feb 2027 05:45 PM,jobs,
2027-02-03 07:30,CHF,Swiss inflation (January),expected,Bigdata.com,Wed 03 Feb 2027 03:30 AM,inflation,
2027-02-03 13:30,USD Gold,US Treasury borrowing plan for the quarter,official,treasury.gov,Wed 03 Feb 2027 09:30 AM,policy,"Date official, usual time"
2027-02-03 15:00,USD,"US services survey, ISM (January)",expected,Bigdata.com,Wed 03 Feb 2027 11:00 AM,other,
2027-02-04 12:00,GBP,Bank of England rate decision with full report,official,bankofengland.co.uk,Thu 04 Feb 2027 08:00 AM,rate decision,"Date official, usual time"
2027-02-04 13:15,EUR,"ECB rate decision (press conference 30 minutes later), the last under Lagarde",official,ecb.europa.eu,Thu 04 Feb 2027 09:15 AM,rate decision,"Date official, usual time"
2027-02-05,Gold Silver AUD NZD,Shanghai gold market shut 5 to 14 February for Chinese New Year,official,Shanghai Gold Exchange,all day,thin,
2027-02-05 13:30,USD,US jobs report (January),official,bls.gov,Fri 05 Feb 2027 09:30 AM,jobs,
2027-02-05 13:30,CAD,Canada jobs (January),official,statcan.gc.ca,Fri 05 Feb 2027 09:30 AM,jobs,"Date official, usual time"
2027-02-08,EUR,Pablo Hernández de Cos takes over as ECB president,official,consilium.europa.eu,all day,policy,
2027-02-09 03:30,AUD,Reserve Bank of Australia rate decision,official,rba.gov.au,Mon 08 Feb 2027 11:30 PM,rate decision,
2027-02-10 01:00,NZD,Reserve Bank of New Zealand rate decision,official,rbnz.govt.nz,Tue 09 Feb 2027 09:00 PM,rate decision,
2027-02-11 13:30,USD,"US inflation, CPI (January)",official,bls.gov,Thu 11 Feb 2027 09:30 AM,inflation,
2027-02-12 13:30,USD,US producer prices (January),official,bls.gov,Fri 12 Feb 2027 09:30 AM,other,
2027-02-15,USD Gold Silver,US holiday (Presidents Day): thin,official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-02-15,USD Gold,US debt limit likely to be reached some time in February; money runs short around December 2027,expected,"ntu.org forecast, 12 Nov 2026",all day,policy,Day is a placeholder for the month
2027-02-16 13:30,CAD,Canada inflation (January),official,statcan.gc.ca,Tue 16 Feb 2027 09:30 AM,inflation,"Date official, usual time"
2027-02-17 07:00,GBP,UK inflation (January),official,"ons.gov.uk, read at financecalendar.com",Wed 17 Feb 2027 03:00 AM,inflation,
2027-02-17 13:30,USD,US retail sales (January),official,whitehouse.gov release schedule,Wed 17 Feb 2027 09:30 AM,other,
2027-02-18 23:30,JPY,Japan inflation (January),official,stat.go.jp,Thu 18 Feb 2027 07:30 PM,inflation,"Date official, usual time"
2027-02-19 00:30,AUD,Australia jobs (January),official,abs.gov.au,Thu 18 Feb 2027 08:30 PM,jobs,
2027-02-23 00:30,AUD,Reserve Bank of Australia minutes,official,rba.gov.au,Mon 22 Feb 2027 08:30 PM,minutes,
2027-02-23 00:30,AUD,Australia wages,official,abs.gov.au,Mon 22 Feb 2027 08:30 PM,other,
2027-02-25 00:30,AUD,Australia inflation (January),official,abs.gov.au,Wed 24 Feb 2027 08:30 PM,inflation,
2027-02-25 13:30,USD,"US growth, second estimate, and PCE inflation (January)",official,bea.gov,Thu 25 Feb 2027 09:30 AM,growth,
2027-02-25 23:30,JPY,Tokyo inflation (February),official,stat.go.jp,Thu 25 Feb 2027 07:30 PM,inflation,"Date official, usual time"
2027-03-01 13:30,CAD,"Canada growth, 4th quarter",official,statcan.gc.ca,Mon 01 Mar 2027 09:30 AM,growth,"Date official, usual time"
2027-03-02 10:00,EUR,"Euro area inflation, first estimate (February)",official,ecb.europa.eu statistics calendar,Tue 02 Mar 2027 06:00 AM,inflation,"Date official, Eurostat usual time"
2027-03-03 14:45,CAD,Bank of Canada rate decision,official,bankofcanada.ca,Wed 03 Mar 2027 10:45 AM,rate decision,
2027-03-04 00:30,AUD,"Australia growth, 4th quarter",official,abs.gov.au,Wed 03 Mar 2027 08:30 PM,growth,
2027-03-05 13:30,USD,US jobs report (February),official,bls.gov,Fri 05 Mar 2027 09:30 AM,jobs,
2027-03-10 13:30,USD,"US inflation, CPI (February)",official,bls.gov,Wed 10 Mar 2027 09:30 AM,inflation,
2027-03-11 07:00,GBP,UK growth (January),official,ons.gov.uk,Thu 11 Mar 2027 03:00 AM,growth,
2027-03-12 13:30,CAD,Canada jobs (February),official,statcan.gc.ca,Fri 12 Mar 2027 09:30 AM,jobs,"Date official, usual time"
2027-03-15 12:30,CAD,Canada inflation (February),official,statcan.gc.ca,Mon 15 Mar 2027 08:30 AM,inflation,"Date official, usual time"
2027-03-17 01:00,NZD,Reserve Bank of New Zealand rate decision with full statement,official,rbnz.govt.nz,Tue 16 Mar 2027 09:00 PM,rate decision,
2027-03-17 18:00,USD,Fed rate decision with new forecasts,official,federalreserve.gov,Wed 17 Mar 2027 02:00 PM,rate decision,The Fed calls dates tentative until the meeting before
2027-03-18 03:00,JPY,Bank of Japan rate decision,official,boj.or.jp,Wed 17 Mar 2027 11:00 PM,rate decision,Date official. No fixed hour: usually 11:30 AM to 1 PM in Tokyo
2027-03-18 08:30,CHF,Swiss National Bank rate decision,official,snb.ch,Thu 18 Mar 2027 04:30 AM,rate decision,
2027-03-18 12:00,GBP,Bank of England rate decision,official,bankofengland.co.uk,Thu 18 Mar 2027 08:00 AM,rate decision,"Date official, usual time"
2027-03-18 13:15,EUR,ECB rate decision (press conference 30 minutes later),official,ecb.europa.eu,Thu 18 Mar 2027 09:15 AM,rate decision,"Date official, usual time"
2027-03-18 23:30,JPY,Japan inflation (February),official,stat.go.jp,Thu 18 Mar 2027 07:30 PM,inflation,"Date official, usual time"
2027-03-19,USD,US government funding runs out,official,"thedailyrecord.com, 14 Dec 2026",all day,policy,
2027-03-23 03:30,AUD,Reserve Bank of Australia rate decision,official,rba.gov.au,Mon 22 Mar 2027 11:30 PM,rate decision,
2027-03-24 00:30,AUD,Australia inflation (February),official,abs.gov.au,Tue 23 Mar 2027 08:30 PM,inflation,
2027-03-24 07:00,GBP,UK inflation (February),official,"ons.gov.uk, read at financecalendar.com",Wed 24 Mar 2027 03:00 AM,inflation,
2027-03-25 23:30,JPY,Tokyo inflation (March),official,stat.go.jp,Thu 25 Mar 2027 07:30 PM,inflation,"Date official, usual time"
2027-03-26,ALL,Good Friday: thin,official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-03-29,EUR GBP CHF AUD NZD,Easter Monday: thin,official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-03-31 00:30,AUD,Australia jobs (February),official,abs.gov.au,Tue 30 Mar 2027 08:30 PM,jobs,
2027-03-31 12:30,USD,"US growth, final, and PCE inflation (February)",official,bea.gov,Wed 31 Mar 2027 08:30 AM,growth,
2027-04-01,JPY,Japan cuts its food sales tax from 8% to 1% for two years,official,newsquawk.com headline,all day,policy,
2027-04-01 09:00,EUR,"Euro area inflation, first estimate (March)",official,ecb.europa.eu statistics calendar,Thu 01 Apr 2027 05:00 AM,inflation,"Date official, Eurostat usual time"
2027-04-02 12:30,USD,US jobs report (March),official,bls.gov,Fri 02 Apr 2027 08:30 AM,jobs,
2027-04-06 01:30,AUD,Reserve Bank of Australia minutes,official,rba.gov.au,Mon 05 Apr 2027 09:30 PM,minutes,
2027-04-09 12:30,CAD,Canada jobs (March),official,statcan.gc.ca,Fri 09 Apr 2027 08:30 AM,jobs,"Date official, usual time"
2027-04-11,EUR,"French presidential election, first round",official,info.gouv.fr,all day,election,Moved forward a week by the Elysee on 23 December 2026; the decree is due in late January
2027-04-13 12:30,USD,"US inflation, CPI (March)",official,bls.gov,Tue 13 Apr 2027 08:30 AM,inflation,
2027-04-15 07:30,CHF,Swiss National Bank discussion summary,official,snb.ch,Thu 15 Apr 2027 03:30 AM,minutes,
2027-04-19 12:30,CAD,Canada inflation (March),official,statcan.gc.ca,Mon 19 Apr 2027 08:30 AM,inflation,"Date official, usual time"
2027-04-21 06:00,GBP,UK inflation (March),official,ons.gov.uk,Wed 21 Apr 2027 02:00 AM,inflation,
2027-04-25,EUR,"French presidential election, second round",official,info.gouv.fr,all day,election,As above
2027-04-28 03:00,JPY,Bank of Japan rate decision with outlook report,official,boj.or.jp,Tue 27 Apr 2027 11:00 PM,rate decision,Date official. No fixed hour: usually 11:30 AM to 1 PM in Tokyo
2027-04-28 13:45,CAD,Bank of Canada rate decision with full report,official,bankofcanada.ca,Wed 28 Apr 2027 09:45 AM,rate decision,
2027-04-28 18:00,USD,Fed rate decision,official,federalreserve.gov,Wed 28 Apr 2027 02:00 PM,rate decision,The Fed calls dates tentative until the meeting before
2027-04-29 11:00,GBP,Bank of England rate decision with full report,official,bankofengland.co.uk,Thu 29 Apr 2027 07:00 AM,rate decision,"Date official, usual time"
2027-04-29 12:15,EUR,ECB rate decision (press conference 30 minutes later),official,ecb.europa.eu,Thu 29 Apr 2027 08:15 AM,rate decision,"Date official, usual time"
2027-04-29 12:30,USD,"US growth, 1st quarter, and PCE inflation (March)",official,bea.gov,Thu 29 Apr 2027 08:30 AM,growth,
2027-04-30,JPY,"Japan Golden Week holidays, 29 April to 5 May: thin",expected,usual Japanese holidays,all day,thin,
2027-05-03,JPY,"Japan Golden Week holidays, 29 April to 5 May: thin",expected,usual Japanese holidays,all day,thin,
2027-05-03 09:00,EUR,"Euro area inflation, first estimate (April)",official,ecb.europa.eu statistics calendar,Mon 03 May 2027 05:00 AM,inflation,"Date official, Eurostat usual time"
2027-05-04 04:30,AUD,Reserve Bank of Australia rate decision,official,rba.gov.au,Tue 04 May 2027 12:30 AM,rate decision,
2027-05-05 02:00,NZD,Reserve Bank of New Zealand rate decision,official,rbnz.govt.nz,Tue 04 May 2027 10:00 PM,rate decision,
2027-05-07 12:30,CAD,Canada jobs (April),official,statcan.gc.ca,Fri 07 May 2027 08:30 AM,jobs,"Date official, usual time"
2027-05-07 12:30,USD,US jobs report (April),official,bls.gov,Fri 07 May 2027 08:30 AM,jobs,
2027-05-12 12:30,USD,"US inflation, CPI (April)",official,bls.gov,Wed 12 May 2027 08:30 AM,inflation,
2027-05-17 12:30,CAD,Canada inflation (April),official,statcan.gc.ca,Mon 17 May 2027 08:30 AM,inflation,"Date official, usual time"
2027-05-18 01:30,AUD,Reserve Bank of Australia minutes,official,rba.gov.au,Mon 17 May 2027 09:30 PM,minutes,
2027-05-19 06:00,GBP,UK inflation (April),official,"ons.gov.uk, read at financecalendar.com",Wed 19 May 2027 02:00 AM,inflation,
2027-05-27 12:30,USD,"US growth, second estimate, and PCE inflation (April)",official,bea.gov,Thu 27 May 2027 08:30 AM,growth,
2027-05-28 12:30,CAD,"Canada growth, 1st quarter",official,statcan.gc.ca,Fri 28 May 2027 08:30 AM,growth,"Date official, usual time"
2027-05-31,USD GBP Gold Silver,US and UK holidays: thin,official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-06-01 09:00,EUR,"Euro area inflation, first estimate (May)",official,ecb.europa.eu statistics calendar,Tue 01 Jun 2027 05:00 AM,inflation,"Date official, Eurostat usual time"
2027-06-02 13:45,CAD,Bank of Canada rate decision,official,bankofcanada.ca,Wed 02 Jun 2027 09:45 AM,rate decision,
2027-06-04 12:30,CAD,Canada jobs (May),official,statcan.gc.ca,Fri 04 Jun 2027 08:30 AM,jobs,"Date official, usual time"
2027-06-04 12:30,USD,US jobs report (May),official,bls.gov,Fri 04 Jun 2027 08:30 AM,jobs,
2027-06-09 18:00,USD,Fed rate decision with new forecasts,official,federalreserve.gov,Wed 09 Jun 2027 02:00 PM,rate decision,The Fed calls dates tentative until the meeting before
2027-06-10 12:15,EUR,ECB rate decision (press conference 30 minutes later),official,ecb.europa.eu,Thu 10 Jun 2027 08:15 AM,rate decision,"Date official, usual time"
2027-06-10 12:30,USD,"US inflation, CPI (May)",official,bls.gov,Thu 10 Jun 2027 08:30 AM,inflation,
2027-06-11 03:00,JPY,Bank of Japan rate decision,official,boj.or.jp,Thu 10 Jun 2027 11:00 PM,rate decision,Date official. No fixed hour: usually 11:30 AM to 1 PM in Tokyo
2027-06-15,CAD USD,"OPEC+ meeting on 2027 oil targets, June, day not set",expected,"newsonair.gov.in, 30 Nov 2026",all day,policy,Day is a placeholder for the month
2027-06-16 02:00,NZD,Reserve Bank of New Zealand rate decision with full statement,official,rbnz.govt.nz,Tue 15 Jun 2027 10:00 PM,rate decision,
2027-06-17 11:00,GBP,Bank of England rate decision,official,bankofengland.co.uk,Thu 17 Jun 2027 07:00 AM,rate decision,"Date official, usual time"
2027-06-18,USD Gold Silver,"US holiday (Juneteenth, observed): thin",official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-06-21 12:30,CAD,Canada inflation (May),official,statcan.gc.ca,Mon 21 Jun 2027 08:30 AM,inflation,"Date official, usual time"
2027-06-22 04:30,AUD,Reserve Bank of Australia rate decision,official,rba.gov.au,Tue 22 Jun 2027 12:30 AM,rate decision,
2027-06-24 07:30,CHF,Swiss National Bank rate decision,official,snb.ch,Thu 24 Jun 2027 03:30 AM,rate decision,
2027-06-25 12:30,USD,"US growth, final, and PCE inflation (May)",official,bea.gov,Fri 25 Jun 2027 08:30 AM,growth,
2027-07-01 09:00,EUR,"Euro area inflation, first estimate (June)",official,ecb.europa.eu statistics calendar,Thu 01 Jul 2027 05:00 AM,inflation,"Date official, Eurostat usual time"
2027-07-02 12:30,USD,US jobs report (June),official,bls.gov,Fri 02 Jul 2027 08:30 AM,jobs,
2027-07-05,USD Gold Silver,"US holiday (Independence Day, observed): thin",official,"gov.uk bank holidays, NYSE holidays",all day,thin,
2027-07-06 01:30,AUD,Reserve Bank of Australia minutes,official,rba.gov.au,Mon 05 Jul 2027 09:30 PM,minutes,
2027-07-14 12:30,USD,"US inflation, CPI (June)",official,bls.gov,Wed 14 Jul 2027 08:30 AM,inflation,
2027-07-21 13:45,CAD,Bank of Canada rate decision with full report,official,bankofcanada.ca,Wed 21 Jul 2027 09:45 AM,rate decision,
2027-07-22 03:00,JPY,Bank of Japan rate decision with outlook report,official,boj.or.jp,Wed 21 Jul 2027 11:00 PM,rate decision,Date official. No fixed hour: usually 11:30 AM to 1 PM in Tokyo
2027-07-22 07:30,CHF,Swiss National Bank discussion summary,official,snb.ch,Thu 22 Jul 2027 03:30 AM,minutes,
2027-07-22 12:15,EUR,ECB rate decision (press conference 30 minutes later),official,ecb.europa.eu,Thu 22 Jul 2027 08:15 AM,rate decision,"Date official, usual time"
2027-07-28 18:00,USD,Fed rate decision,official,federalreserve.gov,Wed 28 Jul 2027 02:00 PM,rate decision,The Fed calls dates tentative until the meeting before
2027-07-29 11:00,GBP,Bank of England rate decision with full report,official,bankofengland.co.uk,Thu 29 Jul 2027 07:00 AM,rate decision,"Date official, usual time"`;
