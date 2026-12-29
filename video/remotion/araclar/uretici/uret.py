import json,sys
R='/home/claude/fanspor-insta/video/';a=open(R+'remotion/src/Icardi.tsx').read()
def uret(ad,klas,proje,sure,sonyazi,vurus,sahne,birlesim,repl=''):
    k=json.load(open(R+f'projeler/{proje}/zamanlama.json'))['kelimeler'];o=[]
    for x in k:
        if x['w'].strip() in ',.!?' and o:o[-1]['w']+=x['w'].strip();o[-1]['e']=x['e']
        else:o.append(dict(x))
    json.dump(o,open(R+f'remotion/src/{klas}_kelimeler.json','w'),ensure_ascii=False)
    bas=a[a.index('import React'):a.index('/* ---------- 1. dedikodu')].replace('icardi_',klas+'_').replace('`icardi/','`'+klas+'/').replace('SURE = 32.0',f'SURE = {sure}')
    kutu=a[a.index('    {son > 0 && <div style={{ position: "absolute", left: 120, top: 1400'):a.index('  </>);\n};\n\n/* ---------- altyazı')]
    alt=a[a.index('/* ---------- altyazı'):a.index('/* ---------- birleştirme')].replace('SON_YAZI = 30.62',f'SON_YAZI = {sonyazi}').replace('.replace("ICARDİ", "ICARDI")',repl)
    son=a[a.index('export const Icardi:'):];son=son[:son.index('  const k1 = ip(')]+'  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>\n    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>\n'+birlesim+son[son.index('    </AbsoluteFill>\n    <AbsoluteFill style={{ background: "radial'):]
    t=f'// {proje}: @fanspor.tr Shorts\n'+bas+sahne.replace('%%KUTU%%',kutu)+alt+f'/* ---------- birleştirme ---------- */\nconst VURUS: [number, number][] = {vurus};\n'+son.replace('Icardi',ad)
    open(R+f'remotion/src/{ad}.tsx','w').write(t)
    open(R+f'remotion/src/{klas}_index.ts','w').write(open(R+'remotion/src/icardi_index.ts').read().replace('Icardi',ad))
    for n in('onizle','render'):open(R+f'remotion/araclar/{klas}_{n}.mjs','w').write(open(R+f'remotion/araclar/icardi_{n}.mjs').read().replace('icardi_index',klas+'_index').replace("'Icardi'",f"'{ad}'").replace('icardi_goruntu',klas+'_goruntu'))
