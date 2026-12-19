import sys; sys.path.insert(0,'/home/claude/brand/ig'); sys.path.insert(0,'/home/claude/brand/final'); sys.path.insert(0,'/home/claude/brand')
import importlib.util
spec=importlib.util.spec_from_file_location('ig','/home/claude/brand/ig/make.py')
src=open('/home/claude/brand/ig/make.py').read()
src=src[:src.index('import sys\nonly=')]  # library part only
ns={}; exec(src,ns)
ar,la,door,window,qr_svg,MR,GD,CR,INK,DP=ns['ar'],ns['la'],ns['door'],ns['window'],ns['qr_svg'],ns['MR'],ns['GD'],ns['CR'],ns['INK'],ns['DP']
import cairosvg
def png(name,W,H,body,transparent=False):
    bg='' if transparent else f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{bg}{body}</svg>'
    cairosvg.svg2png(bytestring=s.encode(),write_to=name,output_width=W,unsafe=True)
WA='''<path fill="#FBF6EE" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2l-.5-.2z"/>'''
def studs(y,W): return ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{GD}"/>' for x in range(40,W,40))
def endcard(name, l1, l2, num=None):
    W,H=1080,1920; o=[f'<rect y="0" width="{W}" height="18" fill="{MR}"/>',studs(40,W)]
    o.append(door(W/2-110*1.9,150,1.9))
    o.append(la('HIMA',58,W/2,780,MR,sp=0.3)[0])
    o.append(ar('حِمَى للأنظمة الأمنية','readex-pro-arabic-600',40,W/2,850,INK))
    o.append(ar(l1,'rakkas-arabic-400',92,W/2,1010,MR))
    if l2: o.append(ar(l2,'rakkas-arabic-400',60,W/2,1100,INK))
    if num: o.append(ns['price'](W/2,1220,num,big=84))
    # whatsapp pill
    o.append(f'<rect x="{W/2-300}" y="1280" width="600" height="110" rx="55" fill="{MR}"/>')
    o.append(f'<g transform="translate({W/2+180} 1305) scale(2.6)">{WA}</g>')
    p,_=la('94346986',58,W/2-40,1356,CR); o.append(p)
    o.append(qr_svg('https://xxcs4.github.io/cctv-edrees/',W/2-130,1460,260))
    o.append(ar('امسح الرمز لزيارة موقعنا','readex-pro-arabic-400',30,W/2,1810,'#6E5A55'))
    o.append(f'<rect y="{H-18}" width="{W}" height="18" fill="{MR}"/>')
    png(name,W,H,''.join(o))
def card(name):
    W,H=960,360; o=[f'<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="46" fill="{CR}" stroke="{MR}" stroke-width="10"/>',
       f'<rect x="22" y="22" width="{W-44}" height="{H-44}" rx="34" fill="none" stroke="{GD}" stroke-width="3"/>']
    o.append(door(W-150,40,0.42))
    o.append(ar('حِمَى للأنظمة الأمنية','rakkas-arabic-400',62,W-180,125,MR,'right'))
    o.append(f'<rect x="60" y="190" width="{W-120}" height="110" rx="55" fill="{MR}"/>')
    o.append(f'<g transform="translate({W-200} 214) scale(2.6)">{WA}</g>')
    p,_=la('94346986',60,W/2-60,265,CR); o.append(p)
    o.append(ar('واتساب','readex-pro-arabic-600',40,W-220,262,CR,'right'))
    png(name,W,H,''.join(o),transparent=True)
def bug(name):
    W,H=92,116; o=[f'<rect x="0" y="0" width="{W}" height="{H}" rx="18" fill="{CR}" fill-opacity=".88"/>', door(13,10,0.3)]
    png(name,W,H,''.join(o),transparent=True)
ENDS={'reel1':('تنبيه فوري على جوالك','باقات شاملة التركيب','184'),
      'reel2':('اعرف من عند الباب','قبل أن تفتح','49'),
      'reel3':('صيانة جميع الماركات','نخبرك بالسعر قبل أي عمل','5'),
      'reel4':('اطمئن على بيتك','من أي مكان','184'),
      'reel5':('اطمئن على بيتك','وأنت مع أهلك','184'),
      'lostkey':('قفل ذكي بالبصمة','شامل التركيب','60')}
if __name__=='__main__':
    for k,(a,b,n) in ENDS.items(): endcard(f'end_{k}.png',a,b,n)
    card('card.png'); bug('bug.png'); print('ok')
