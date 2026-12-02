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

def fetch(query, title, key, imgdir, creditsfile, tries=6):
    """Download the 1280px version of a Commons file into imgdir/key.jpg and record its credit."""
    import os
    from PIL import Image
    o = [x for x in search(query, 12) if x['title'] == title][0]
    u = o['url'].split('?')[0]; name = u.rsplit('/', 1)[1]
    t = u.replace('/commons/', '/commons/thumb/') + '/1280px-' + name
    tmp = '/tmp/' + key + '.dl'
    for i in range(tries):
        r = subprocess.run(['curl', '-s', '-m', '60', '-A', UA, '-o', tmp, '-w', '%{http_code}', t], capture_output=True, text=True)
        if r.stdout == '200': break
        time.sleep(20)
    im = Image.open(tmp).convert('RGB')
    im.save(os.path.join(imgdir, key + '.jpg'), quality=84, optimize=True, progressive=True)
    c = json.load(open(creditsfile)) if os.path.exists(creditsfile) else {}
    c[key] = {'artist': o['artist'], 'license': o['license'], 'page': o['page'], 'w': im.size[0], 'h': im.size[1]}
    json.dump(c, open(creditsfile, 'w'), indent=1, ensure_ascii=False)
    return c[key]
