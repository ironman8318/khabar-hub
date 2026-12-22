import calendar,json,time,urllib.request,feedparser
from concurrent.futures import ThreadPoolExecutor
U='''mint-money https://www.livemint.com/rss/money
mint-markets https://www.livemint.com/rss/markets
mint-mf https://www.livemint.com/rss/mutual-fund
et-mf https://economictimes.indiatimes.com/mf/rssfeeds/359241701.cms
et-markets https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms
et-wealth https://economictimes.indiatimes.com/wealth/rssfeeds/837555174.cms
et-ipo https://economictimes.indiatimes.com/markets/ipos/fpos/rssfeeds/14655708.cms
et-commod https://economictimes.indiatimes.com/markets/commodities/rssfeeds/1808152121.cms
et-crypto https://economictimes.indiatimes.com/markets/cryptocurrency/rssfeeds/82519373.cms
et-bonds https://economictimes.indiatimes.com/markets/bonds/rssfeeds/2146846.cms
bs-markets https://www.business-standard.com/rss/markets-106.rss
bs-pf https://www.business-standard.com/rss/finance/personal-finance-10313.rss
mc-top https://www.moneycontrol.com/rss/MCtopnews.xml
mc-market https://www.moneycontrol.com/rss/marketreports.xml
bl-markets https://www.thehindubusinessline.com/markets/feeder/default.rss
bl-gold https://www.thehindubusinessline.com/markets/gold/feeder/default.rss
bl-portfolio https://www.thehindubusinessline.com/portfolio/feeder/default.rss
bl-money https://www.thehindubusinessline.com/money-and-banking/feeder/default.rss
fe-money https://www.financialexpress.com/money/feed/
fe-market https://www.financialexpress.com/market/feed/
cnbc-pf https://www.cnbctv18.com/commonfeeds/v1/cne/rss/personal-finance.xml
cnbc-market https://www.cnbctv18.com/commonfeeds/v1/cne/rss/market.xml
ndtv https://feeds.feedburner.com/ndtvprofit-latest
sebi https://www.sebi.gov.in/sebirss.xml
rbi https://www.rbi.org.in/pressreleases_rss.xml
freefincal https://freefincal.com/feed/
outlookmoney https://www.outlookmoney.com/feed
hindu-biz https://www.thehindu.com/business/markets/feeder/default.rss
news18 https://www.news18.com/commonfeeds/v1/eng/rss/business/savings-and-investments.xml
indianexpress https://indianexpress.com/section/business/market/feed/
zeebiz https://www.zeebiz.com/personal-finance.xml
upstox https://upstox.com/news/feed/
coindesk https://www.coindesk.com/arc/outboundfeeds/rss/'''
def one(l):
    n,u=l.split();o={'n':n,'u':u}
    try:
        r=urllib.request.Request(u,headers={'User-Agent':'KhabarHubBot/1.0 (RSS news reader)','Accept':'application/rss+xml, application/xml, */*'})
        f=feedparser.parse(urllib.request.urlopen(r,timeout=20).read());now=time.time()
        t=sorted(((now-calendar.timegm(e.get('published_parsed') or e.get('updated_parsed') or time.gmtime(0)))/3600 for e in f.entries))
        o|={'count':len(f.entries),'newest_h':round(t[0],1) if t else None,'median_h':round(t[len(t)//2],1) if t else None,'last7d':sum(x<168 for x in t),'items':[[e.get('title','')[:160],e.get('summary','')[:260],e.get('link','')] for e in f.entries[:40]]}
    except Exception as e:o['err']=f'{type(e).__name__}: {e}'[:120]
    return o
with ThreadPoolExecutor(8) as p:json.dump(list(p.map(one,U.splitlines())),open('probe.json','w'),ensure_ascii=False,indent=0)
