import subprocess
def ses(proje,klas,D,muz,ef,trb):
    s=open('/home/claude/w/ses_sablon.py').read().replace('%%MUZ%%',muz).replace('%%EF%%',ef).replace('%%TRB%%',trb).replace('icardi-gaziantep',proje).replace('public/icardi/',f'public/{klas}/').replace('D=32.0',f'D={D}').replace('/home/claude/w/ses_ton.wav',f'/home/claude/w/ses_ton_{klas}.wav')
    p=f'/home/claude/fanspor-insta/video/remotion/araclar/{klas}_ses.py';open(p,'w').write(s);print(subprocess.run(['python3',p],capture_output=True,text=True))
