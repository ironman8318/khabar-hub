import calendar,json,time,urllib.request,feedparser
from concurrent.futures import ThreadPoolExecutor
T='https://timesofindia.indiatimes.com/rssfeeds/%s.cms'
U='''c-hindu https://www.thehindu.com/sport/cricket/feeder/default.rss
c-toi https://timesofindia.indiatimes.com/rssfeeds/54829575.cms
c-toisport https://timesofindia.indiatimes.com/rssfeeds/4719148.cms
c-ht https://www.hindustantimes.com/feeds/rss/cricket/rssfeed.xml
c-ndtv https://feeds.feedburner.com/ndtvsports-cricket
c-cricinfo https://www.espncricinfo.com/rss/content/story/feeds/0.xml
c-cricinfoind https://www.espncricinfo.com/rss/content/story/feeds/6.xml
c-bbc https://feeds.bbci.co.uk/sport/cricket/rss.xml
c-sportstar https://sportstar.thehindu.com/cricket/feeder/default.rss
c-sportstaripl https://sportstar.thehindu.com/cricket/ipl/feeder/default.rss
c-mint https://www.livemint.com/rss/sports
c-crictracker https://www.crictracker.com/feed/
c-dna https://www.dnaindia.com/feeds/cricket.xml
c-guardian https://www.theguardian.com/sport/cricket/rss
c-deccan https://www.deccanherald.com/rss/sports.rss
h-hindu https://www.thehindu.com/sci-tech/health/feeder/default.rss
h-toi https://timesofindia.indiatimes.com/rssfeeds/3908999.cms
h-ht https://www.hindustantimes.com/feeds/rss/lifestyle/health/rssfeed.xml
h-et https://health.economictimes.indiatimes.com/rss/topstories
h-etpolicy https://health.economictimes.indiatimes.com/rss/policy
h-etpharma https://pharma.economictimes.indiatimes.com/rss/topstories
h-meddialog https://medicaldialogues.in/feed
h-who https://www.who.int/rss-feeds/news-english.xml
h-mint https://www.livemint.com/rss/science
h-dna https://www.dnaindia.com/feeds/health.xml
h-ndtv https://feeds.feedburner.com/ndtvcooks-latest
h-ndtvh https://feeds.feedburner.com/ndtvnews-health
h-bbc https://feeds.bbci.co.uk/news/health/rss.xml
h-theprint https://theprint.in/category/health/feed/
h-guardian https://www.theguardian.com/society/health/rss
h-cnbc https://www.cnbctv18.com/commonfeeds/v1/cne/rss/healthcare.xml
h-hindufit https://www.thehindu.com/life-and-style/fitness/feeder/default.rss
j-ethr https://hr.economictimes.indiatimes.com/rss/topstories
j-ethrind https://hr.economictimes.indiatimes.com/rss/industry
j-etjobs https://economictimes.indiatimes.com/jobs/rssfeeds/107115.cms
j-ettech https://economictimes.indiatimes.com/tech/rssfeeds/13357270.cms
j-etind https://economictimes.indiatimes.com/industry/rssfeeds/13352306.cms
j-mintco https://www.livemint.com/rss/companies
j-toibiz https://timesofindia.indiatimes.com/rssfeeds/1898055.cms
j-htbiz https://www.hindustantimes.com/feeds/rss/business/rssfeed.xml
j-httrend https://www.hindustantimes.com/feeds/rss/trending/rssfeed.xml
j-blit https://www.thehindubusinessline.com/info-tech/feeder/default.rss
j-blco https://www.thehindubusinessline.com/companies/feeder/default.rss
j-inc42 https://inc42.com/feed/
j-entrackr https://entrackr.com/rss
j-yourstory https://yourstory.com/feed
j-tclay https://techcrunch.com/tag/layoffs/feed/
j-hindubiz https://www.thehindu.com/business/feeder/default.rss
j-ndtvp https://feeds.feedburner.com/ndtvprofit-latest
j-cnbcit https://www.cnbctv18.com/commonfeeds/v1/cne/rss/technology.xml
j-cnbcbiz https://www.cnbctv18.com/commonfeeds/v1/cne/rss/business.xml
j-peoplematters https://www.peoplematters.in/rss
j-register https://www.theregister.com/headlines.atom'''
def one(l):
    n,u=l.split(' ',1);o={'n':n,'u':u}
    try:
        r=urllib.request.Request(u,headers={'User-Agent':'KhabarHubBot/1.0 (RSS news reader)','Accept':'application/rss+xml, application/xml, */*'})
        f=feedparser.parse(urllib.request.urlopen(r,timeout=20).read());now=time.time()
        t=sorted(((now-calendar.timegm(e.get('published_parsed') or e.get('updated_parsed') or time.gmtime(0)))/3600 for e in f.entries))
        o|={'count':len(f.entries),'newest_h':round(t[0],1) if t else None,'last2d':sum(x<48 for x in t),'items':[[e.get('title','')[:170],''] for e in f.entries[:60]]}
    except Exception as e:o['err']=f'{type(e).__name__}: {e}'[:90]
    return o
with ThreadPoolExecutor(8) as p:json.dump(list(p.map(one,U.splitlines())),open('probe.json','w'),ensure_ascii=False,indent=0)
