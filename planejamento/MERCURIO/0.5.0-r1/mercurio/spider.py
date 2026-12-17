"""Opt-in Scrapy adapter for explicit authorized URLs, with HTTPS fallback."""
import json, math, time
from pathlib import Path
from urllib.robotparser import RobotFileParser
from .collection import target, resolve_public, fetch, collect
from .engines import snapshot_import
from .core import Store
AGENT='MercurioResearch/0.5 (+commercial-research; contact configured by operator)'

def config(data):
    if data.get('authorized') is not True: raise ValueError('Autorização expressa obrigatória')
    urls=data.get('urls'); delay=data.get('delay',3)
    if not isinstance(urls,list) or not 1<=len(urls)<=50 or len(set(urls))!=len(urls): raise ValueError('1–50 URLs únicas')
    if type(delay) not in (int,float) or not math.isfinite(delay) or not 2<=delay<=60: raise ValueError('Intervalo 2–60 segundos')
    contact=data.get('contact','')
    if not isinstance(contact,str) or not 3<=len(contact)<=120 or any(ord(c)<32 or ord(c)>126 for c in contact): raise ValueError('Informe contato identificável ASCII')
    return [(url,*target(url)) for url in urls],float(delay),f'MercurioResearch/0.5 ({contact})'

def crawl(db,data,backend='auto'):
    urls,delay,agent=config(data)
    if backend not in ('auto','scrapy','fallback'): raise ValueError('Backend inválido')
    if backend!='fallback':
        try: import scrapy; from scrapy.crawler import CrawlerProcess
        except ImportError:
            if backend=='scrapy': raise
        else:
            # Explicit host allowlist, no links discovered, no redirects or proxy.
            # Preflight fails closed on robots errors and checks declared crawl delays.
            for url,host,path in urls:
                resolve_public(host)
                status,body=fetch(host,'/robots.txt',512*1024,('text/plain',))
                if status==200:
                    p=RobotFileParser(); p.parse(body.splitlines())
                    if not p.can_fetch(agent,url): raise ValueError('robots.txt proibiu '+url)
                    rate=p.request_rate(agent); delay=max(delay,p.crawl_delay(agent) or 0,rate.seconds/rate.requests if rate else 0)
                elif status!=404: raise ValueError('robots.txt não verificado')
                if delay>60: raise ValueError("Intervalo da fonte excede limite")
                time.sleep(delay)
            if delay>60: raise ValueError('Intervalo da fonte excede limite')
            results=[]
            class Offers(scrapy.Spider):
                name='mercurio_offers'; start_urls=[u[0] for u in urls]; allowed_domains=list({u[1] for u in urls})
                def parse(self,response):
                    s=Store(db)
                    try: results.append({'url':response.url,**snapshot_import(s,response.url,response.text,False)})
                    except ValueError as exc: results.append({'url':response.url,'error':str(exc)})
                    finally: s.close()
            settings={'ROBOTSTXT_OBEY':True,'USER_AGENT':agent,'ROBOTSTXT_USER_AGENT':'MercurioResearch','DOWNLOAD_DELAY':delay,'RANDOMIZE_DOWNLOAD_DELAY':False,'CONCURRENT_REQUESTS':1,'CONCURRENT_REQUESTS_PER_DOMAIN':1,'REDIRECT_ENABLED':False,'METAREFRESH_ENABLED':False,'RETRY_ENABLED':False,'COOKIES_ENABLED':False,'HTTPPROXY_ENABLED':False,'DOWNLOADER_CLIENTCONTEXTFACTORY':'scrapy.core.downloader.contextfactory.BrowserLikeContextFactory','DOWNLOAD_TIMEOUT':20,'DOWNLOAD_MAXSIZE':8*1024*1024,'TELNETCONSOLE_ENABLED':False,'CLOSESPIDER_PAGECOUNT':len(urls)+len(set(u[1] for u in urls))}
            process=CrawlerProcess(settings); process.crawl(Offers); process.start()
            return {'engine':'Scrapy','requested':len(urls),'results':results,'unreported':len(urls)-len(results)}
    # Existing pinned HTTPS transport has its own robots preflight and fixed agent.
    s=Store(db); results=[]
    try:
        for url,_,_ in urls:
            try: results.append({'url':url,**collect(s,url,authorized=True,sleeper=lambda n:time.sleep(max(n,delay)))})
            except (ValueError,OSError,UnicodeError) as exc: results.append({'url':url,'error':str(exc)})
            time.sleep(delay)
    finally: s.close()
    return {'engine':'HTTPS fallback (MercurioResearch/0.5)','requested':len(urls),'results':results}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('config');p.add_argument('--db',required=True);p.add_argument('--backend',choices=['auto','scrapy','fallback'],default='auto');a=p.parse_args();print(json.dumps(crawl(a.db,json.loads(Path(a.config).read_text(encoding='utf-8')),a.backend),ensure_ascii=False,indent=2))
