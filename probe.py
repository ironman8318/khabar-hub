import calendar,json,time,urllib.request,feedparser
from concurrent.futures import ThreadPoolExecutor
U='''hindu-nat https://www.thehindu.com/news/national/feeder/default.rss
hindu-elec https://www.thehindu.com/elections/feeder/default.rss
hindu-tn https://www.thehindu.com/news/national/tamil-nadu/feeder/default.rss
hindu-ka https://www.thehindu.com/news/national/karnataka/feeder/default.rss
hindu-kl https://www.thehindu.com/news/national/kerala/feeder/default.rss
hindu-ap https://www.thehindu.com/news/national/andhra-pradesh/feeder/default.rss
hindu-ts https://www.thehindu.com/news/national/telangana/feeder/default.rss
hindu-other https://www.thehindu.com/news/national/other-states/feeder/default.rss
hindu-edu https://www.thehindu.com/education/feeder/default.rss
ie-main https://indianexpress.com/feed/
ie-fb https://feeds.feedburner.com/indianexpress
ie-pol https://indianexpress.com/section/political-pulse/feed/
toi-india https://timesofindia.indiatimes.com/rssfeeds/-2128936835.cms
toi-edu https://timesofindia.indiatimes.com/rssfeeds/913168846.cms
toi-mumbai https://timesofindia.indiatimes.com/rssfeeds/-2128838597.cms
toi-delhi https://timesofindia.indiatimes.com/rssfeeds/-2128839596.cms
toi-lucknow https://timesofindia.indiatimes.com/rssfeeds/-2128819658.cms
toi-patna https://timesofindia.indiatimes.com/rssfeeds/-2128817995.cms
toi-kolkata https://timesofindia.indiatimes.com/rssfeeds/-2128830821.cms
toi-ahmedabad https://timesofindia.indiatimes.com/rssfeeds/-2128821153.cms
toi-jaipur https://timesofindia.indiatimes.com/rssfeeds/3012544.cms
toi-bhopal https://timesofindia.indiatimes.com/rssfeeds/9644624.cms
ht-india https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml
ht-edu https://www.hindustantimes.com/feeds/rss/education/rssfeed.xml
ht-exam https://www.hindustantimes.com/feeds/rss/education/competitive-exams/rssfeed.xml
ht-emp https://www.hindustantimes.com/feeds/rss/education/employment-news/rssfeed.xml
ht-cities https://www.hindustantimes.com/feeds/rss/cities/rssfeed.xml
ht-elec https://www.hindustantimes.com/feeds/rss/elections/rssfeed.xml
ndtv-india https://feeds.feedburner.com/ndtvnews-india-news
ndtv-edu https://feeds.feedburner.com/ndtvnews-education
ndtv-cities https://feeds.feedburner.com/ndtvnews-cities-news
it-india https://www.indiatoday.in/rss/1206514
it-edu https://www.indiatoday.in/rss/1206614
theprint-pol https://theprint.in/category/politics/feed/
theprint-gov https://theprint.in/category/india/governance/feed/
scroll https://scroll.in/feed
swarajya https://swarajyamag.com/feed
news18-pol https://www.news18.com/commonfeeds/v1/eng/rss/politics.xml
cnbc-pol https://www.cnbctv18.com/commonfeeds/v1/cne/rss/politics.xml
et-pol https://economictimes.indiatimes.com/news/politics-and-nation/rssfeeds/1052732854.cms
mint-pol https://www.livemint.com/rss/politics
mint-news https://www.livemint.com/rss/news
mint-edu https://www.livemint.com/rss/education
livelaw https://www.livelaw.in/google_feeds.xml
barbench https://www.barandbench.com/feed
pib https://www.pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=3
prs https://prsindia.org/feed
dnaindia https://www.dnaindia.com/feeds/india.xml
deccan https://www.deccanherald.com/rss/india.rss
newindian https://www.newindianexpress.com/Nation/rssfeed/?id=170&getXmlFeed=true
firstpost https://www.firstpost.com/commonfeeds/v1/mfp/rss/india.xml
careers360 https://news.careers360.com/feed
jagranjosh https://www.jagranjosh.com/rss/josh/education.xml
zee-india https://zeenews.india.com/rss/india-national-news.xml
zee-tech https://zeenews.india.com/rss/technology-news.xml
gadgets360 https://feeds.feedburner.com/gadgets360-latest
medianama https://www.medianama.com/feed/
et-tech https://economictimes.indiatimes.com/tech/rssfeeds/13357270.cms
et-ciso https://ciso.economictimes.indiatimes.com/rss/topstories
et-bfsi https://bfsi.economictimes.indiatimes.com/rss/topstories
the420 https://the420.in/feed/
boom https://www.boomlive.in/google_feeds.xml
altnews https://www.altnews.in/feed/
tribune https://www.tribuneindia.com/rss/feed?catId=1'''
def one(l):
    n,u=l.split(' ',1);o={'n':n,'u':u}
    try:
        r=urllib.request.Request(u,headers={'User-Agent':'KhabarHubBot/1.0 (RSS news reader)','Accept':'application/rss+xml, application/xml, */*'})
        f=feedparser.parse(urllib.request.urlopen(r,timeout=20).read());now=time.time()
        t=sorted(((now-calendar.timegm(e.get('published_parsed') or e.get('updated_parsed') or time.gmtime(0)))/3600 for e in f.entries))
        o|={'count':len(f.entries),'newest_h':round(t[0],1) if t else None,'last2d':sum(x<48 for x in t),'items':[[e.get('title','')[:170],e.get('summary','')[:260]] for e in f.entries[:60]]}
    except Exception as e:o['err']=f'{type(e).__name__}: {e}'[:90]
    return o
with ThreadPoolExecutor(8) as p:json.dump(list(p.map(one,U.splitlines())),open('probe.json','w'),ensure_ascii=False,indent=0)
