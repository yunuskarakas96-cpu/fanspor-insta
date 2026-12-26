import json,glob,os,requests
os.makedirs('hazir_video/_kontrol',exist_ok=True)
for n in ['simeone-15-yil','tahmin-et-3','sane-gol-basina','ali-dia','ronaldo-messi-ucl','ronaldo-messi-54','istanbul-2005','arda-gulerinho']:
    i=json.load(open(f'video/projeler/{n}/youtube.json'))['id']
    for k in ['oardefault','oar2','hqdefault','maxresdefault','frame0']:
        r=requests.get(f'https://i.ytimg.com/vi/{i}/{k}.jpg',timeout=30);print(n,k,r.status_code,len(r.content))
        if r.ok:open(f'hazir_video/_kontrol/{n}_{k}.jpg','wb').write(r.content)
