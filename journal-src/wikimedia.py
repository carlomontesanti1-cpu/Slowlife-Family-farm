import json,subprocess,sys,urllib.parse,re,html,time
UA='SlowlifeFamilyFarmJournal/1.0 (https://www.slowlifefamilyfarm.com; info@slowlifefamilyfarm.com)'
def api(params):
    url='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params)
    for i in range(4):
        r=subprocess.run(['curl','-s','-m','25','-A',UA,url],capture_output=True,text=True)
        try: return json.loads(r.stdout)
        except Exception: time.sleep(3)
    return {}
def search(q,n=8):
    d=api({'action':'query','format':'json','generator':'search','gsrsearch':q+' filetype:bitmap','gsrnamespace':6,'gsrlimit':n,'prop':'imageinfo','iiprop':'url|size|extmetadata|mime','iiurlwidth':1600})
    out=[]
    for p in (d.get('query',{}).get('pages',{}) or {}).values():
        ii=p['imageinfo'][0]; m=ii.get('extmetadata',{})
        g=lambda k: re.sub('<[^>]+>','',html.unescape(m.get(k,{}).get('value',''))).strip()
        out.append({'title':p['title'],'w':ii['width'],'h':ii['height'],'mime':ii['mime'],'thumb':ii.get('thumburl'),'url':ii.get('url'),'page':ii.get('descriptionurl'),'license':g('LicenseShortName'),'artist':g('Artist')[:80],'idx':p.get('index',99)})
    return sorted(out,key=lambda x:x['idx'])
if __name__=='__main__':
    for q in sys.argv[1:]:
        print('==',q)
        for o in search(q): print(f"  {o['w']}x{o['h']} | {o['license']} | {o['artist']} | {o['title']}")
        time.sleep(2)
