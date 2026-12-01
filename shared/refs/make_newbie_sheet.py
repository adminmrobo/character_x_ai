# 새 일일 알바 기본 설정 시트(코드로 그린 원본 디자인) — newbie_sheet.png
SKIN="#f7dcc8"; SKS="#e9bfa6"; HAIR="#f2b27e"; HAIRD="#d98c55"; HAIRL="#ffd3a6"; EYE="#8a63c9"; EYED="#4b2f7a"
SHIRT="#ffffff"; SHS="#dfe3ea"; APRON="#8fd8bc"; APS="#5fb898"; PANT="#d9c39c"; PANS="#b9a078"; SHOE="#6b4a35"; GOLD="#e9b93b"; LINE="#4a3a33"; LAN="#3b6fb5"
def eye(x,y,s=1,closed=False,wide=False):
    if closed: return f'<path d="M{x-7*s},{y} Q{x},{y+5*s} {x+7*s},{y}" stroke="{LINE}" stroke-width="2.2" fill="none"/>'
    ry=9*s if wide else 8*s
    return (f'<ellipse cx="{x}" cy="{y}" rx="{6*s}" ry="{ry}" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
            f'<ellipse cx="{x}" cy="{y+1*s}" rx="{4.6*s}" ry="{ry-1.8*s}" fill="{EYE}"/><ellipse cx="{x}" cy="{y+2*s}" rx="{2.4*s}" ry="{3.6*s}" fill="{EYED}"/>'
            f'<circle cx="{x-1.8*s}" cy="{y-2.5*s}" r="{1.7*s}" fill="#fff"/><path d="M{x-7*s},{y-ry+1} Q{x},{y-ry-3*s} {x+7*s},{y-ry+1}" stroke="{LINE}" stroke-width="2.4" fill="none"/>')
def head_front(cx,cy,s=1,expr="smile"):
    o=[]
    o.append(f'<path d="M{cx-46*s},{cy-10*s} Q{cx-50*s},{cy+55*s} {cx-40*s},{cy+70*s} L{cx+40*s},{cy+70*s} Q{cx+50*s},{cy+55*s} {cx+46*s},{cy-10*s} Z" fill="{HAIRD}"/>')
    o.append(f'<ellipse cx="{cx}" cy="{cy+6*s}" rx="{36*s}" ry="{42*s}" fill="{SKIN}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<path d="M{cx-44*s},{cy+5*s} Q{cx-48*s},{cy-52*s} {cx},{cy-50*s} Q{cx+48*s},{cy-52*s} {cx+44*s},{cy+5*s} Q{cx+40*s},{cy-18*s} {cx+20*s},{cy-22*s} Q{cx-5*s},{cy-14*s} {cx-30*s},{cy+2*s} Q{cx-34*s},{cy-14*s} {cx-44*s},{cy+5*s} Z" fill="{HAIR}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<path d="M{cx-44*s},{cy+5*s} Q{cx-50*s},{cy+40*s} {cx-42*s},{cy+66*s} L{cx-32*s},{cy+40*s} Z" fill="{HAIR}" stroke="{LINE}" stroke-width="1.2"/><path d="M{cx+44*s},{cy+5*s} Q{cx+50*s},{cy+40*s} {cx+42*s},{cy+66*s} L{cx+32*s},{cy+40*s} Z" fill="{HAIR}" stroke="{LINE}" stroke-width="1.2"/>')
    o.append(f'<path d="M{cx-18*s},{cy-40*s} Q{cx+5*s},{cy-35*s} {cx+22*s},{cy-24*s}" stroke="{HAIRL}" stroke-width="{3*s}" fill="none"/>')
    # 초승달 머리핀: 인물의 오른쪽 = 앞모습에서 보는 사람의 왼쪽
    o.append(f'<path d="M{cx-36*s},{cy-22*s} a{8*s},{8*s} 0 1,0 {12*s},{-8*s} a{6*s},{6*s} 0 1,1 {-12*s},{8*s} Z" fill="{GOLD}" stroke="{LINE}" stroke-width="1"/>')
    ey=cy+8*s
    if expr=="smile": o+= [eye(cx-14*s,ey,s,closed=True), eye(cx+14*s,ey,s,closed=True), f'<path d="M{cx-8*s},{cy+28*s} Q{cx},{cy+37*s} {cx+8*s},{cy+28*s} Z" fill="#c9574f" stroke="{LINE}" stroke-width="1.2"/>']
    elif expr=="surprise": o+= [eye(cx-14*s,ey,s,wide=True), eye(cx+14*s,ey,s,wide=True), f'<ellipse cx="{cx}" cy="{cy+31*s}" rx="{4*s}" ry="{5.5*s}" fill="#c9574f" stroke="{LINE}" stroke-width="1.2"/>']
    else: o+= [eye(cx-14*s,ey,s), eye(cx+14*s,ey,s), f'<path d="M{cx-6*s},{cy+30*s} Q{cx},{cy+33*s} {cx+6*s},{cy+30*s}" stroke="{LINE}" stroke-width="1.8" fill="none"/>']
    o.append(f'<ellipse cx="{cx-22*s}" cy="{cy+22*s}" rx="{5*s}" ry="{2.5*s}" fill="#f2a9a0" opacity=".6"/><ellipse cx="{cx+22*s}" cy="{cy+22*s}" rx="{5*s}" ry="{2.5*s}" fill="#f2a9a0" opacity=".6"/>')
    o.append(f'<path d="M{cx-21*s},{ey-14*s} q{7*s},{-4*s} {13*s},{-1*s}" stroke="{HAIRD}" stroke-width="2" fill="none"/><path d="M{cx+21*s},{ey-14*s} q{-7*s},{-4*s} {-13*s},{-1*s}" stroke="{HAIRD}" stroke-width="2" fill="none"/>')
    return "".join(o)
def body_front(cx,top):
    t=top; o=[]
    o.append(f'<rect x="{cx-8}" y="{t-6}" width="16" height="16" fill="{SKIN}"/>')
    o.append(f'<path d="M{cx-40},{t+8} Q{cx},{t} {cx+40},{t+8} L{cx+46},{t+60} L{cx+62},{t+120} L{cx+48},{t+124} L{cx+34},{t+70} L{cx+34},{t+120} L{cx-34},{t+120} L{cx-34},{t+70} L{cx-48},{t+124} L{cx-62},{t+120} L{cx-46},{t+60} Z" fill="{SHIRT}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<circle cx="{cx-56}" cy="{t+128}" r="8" fill="{SKIN}" stroke="{LINE}" stroke-width="1.2"/><circle cx="{cx+56}" cy="{t+128}" r="8" fill="{SKIN}" stroke="{LINE}" stroke-width="1.2"/>')
    o.append(f'<path d="M{cx-12},{t+4} L{cx},{t+18} L{cx+12},{t+4}" fill="{SHS}" stroke="{LINE}" stroke-width="1.2"/>')
    o.append(f'<path d="M{cx-36},{t+118} L{cx-38},{t+250} L{cx-6},{t+250} L{cx},{t+150} L{cx+6},{t+250} L{cx+38},{t+250} L{cx+36},{t+118} Z" fill="{PANT}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<path d="M{cx-26},{t+22} L{cx+26},{t+22} L{cx+30},{t+92} L{cx+40},{t+190} L{cx-40},{t+190} L{cx-30},{t+92} Z" fill="{APRON}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<line x1="{cx-26}" y1="{t+22}" x2="{cx-14}" y2="{t+2}" stroke="{APS}" stroke-width="4"/><line x1="{cx+26}" y1="{t+22}" x2="{cx+14}" y2="{t+2}" stroke="{APS}" stroke-width="4"/>')
    o.append(f'<rect x="{cx-16}" y="{t+120}" width="32" height="24" rx="3" fill="{APS}" opacity=".6"/>')
    o.append(f'<path d="M{cx-9},{t+6} L{cx+6},{t+66} M{cx+9},{t+6} L{cx+6},{t+66}" stroke="{LAN}" stroke-width="2"/><rect x="{cx-4}" y="{t+64}" width="20" height="26" rx="2" fill="#fff" stroke="{LINE}" stroke-width="1.2"/><rect x="{cx-4}" y="{t+64}" width="20" height="6" fill="{LAN}"/><circle cx="{cx+6}" cy="{t+79}" r="4" fill="{SHS}"/>')
    o.append(f'<path d="M{cx-38},{t+250} l-4,10 l30,0 l4,-10 Z" fill="{SHOE}"/><path d="M{cx+38},{t+250} l4,10 l-30,0 l-4,-10 Z" fill="{SHOE}"/>')
    return "".join(o)
def front(cx): return body_front(cx,215)+head_front(cx,150)
def back(cx):
    t=215; o=[body_front(cx,t).replace(APRON,PANT) ]  # 뒤: 앞치마 몸판 대신 바지·셔츠
    o=[f'<rect x="{cx-8}" y="{t-6}" width="16" height="16" fill="{SKIN}"/>',
       f'<path d="M{cx-40},{t+8} Q{cx},{t} {cx+40},{t+8} L{cx+46},{t+60} L{cx+62},{t+120} L{cx+48},{t+124} L{cx+34},{t+70} L{cx+34},{t+120} L{cx-34},{t+120} L{cx-34},{t+70} L{cx-48},{t+124} L{cx-62},{t+120} L{cx-46},{t+60} Z" fill="{SHIRT}" stroke="{LINE}" stroke-width="1.5"/>',
       f'<circle cx="{cx-56}" cy="{t+128}" r="8" fill="{SKIN}" stroke="{LINE}" stroke-width="1.2"/><circle cx="{cx+56}" cy="{t+128}" r="8" fill="{SKIN}" stroke="{LINE}" stroke-width="1.2"/>',
       f'<path d="M{cx-36},{t+118} L{cx-38},{t+250} L{cx-6},{t+250} L{cx},{t+150} L{cx+6},{t+250} L{cx+38},{t+250} L{cx+36},{t+118} Z" fill="{PANT}" stroke="{LINE}" stroke-width="1.5"/>',
       f'<path d="M{cx-14},{t+2} L{cx-28},{t+92} M{cx+14},{t+2} L{cx+28},{t+92}" stroke="{APS}" stroke-width="4"/><rect x="{cx-34}" y="{t+88}" width="68" height="8" fill="{APRON}" stroke="{LINE}"/>',
       f'<path d="M{cx},{t+92} l-22,-12 l0,24 Z M{cx},{t+92} l22,-12 l0,24 Z" fill="{APRON}" stroke="{LINE}" stroke-width="1.2"/><path d="M{cx-4},{t+96} l-8,40 M{cx+4},{t+96} l8,40" stroke="{APRON}" stroke-width="6"/>',
       f'<path d="M{cx-38},{t+250} l-4,10 l30,0 l4,-10 Z" fill="{SHOE}"/><path d="M{cx+38},{t+250} l4,10 l-30,0 l-4,-10 Z" fill="{SHOE}"/>']
    cy=150
    o.append(f'<path d="M{cx-46},{cy-10} Q{cx-50},{cy+55} {cx-40},{cy+72} L{cx+40},{cy+72} Q{cx+50},{cy+55} {cx+46},{cy-10} Q{cx+44},{cy-54} {cx},{cy-52} Q{cx-44},{cy-54} {cx-46},{cy-10} Z" fill="{HAIR}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<path d="M{cx-20},{cy-30} Q{cx-24},{cy+30} {cx-18},{cy+66} M{cx+4},{cy-40} Q{cx+2},{cy+20} {cx+6},{cy+68} M{cx+26},{cy-28} Q{cx+28},{cy+30} {cx+24},{cy+66}" stroke="{HAIRD}" stroke-width="2" fill="none"/>')
    o.append(f'<path d="M{cx+36},{cy-22} a8,8 0 1,1 -12,-8 a6,6 0 1,0 12,8 Z" fill="{GOLD}" stroke="{LINE}" stroke-width="1"/>')  # 뒤에서 보면 인물의 오른쪽 = 보는 사람의 오른쪽
    return "".join(o)
def side(cx):
    t=215; cy=150; o=[]
    o.append(f'<path d="M{cx+10},{cy-20} Q{cx+50},{cy+20} {cx+34},{cy+72} L{cx-6},{cy+60} Z" fill="{HAIRD}"/>')
    o.append(f'<rect x="{cx-6}" y="{t-6}" width="14" height="16" fill="{SKIN}"/>')
    o.append(f'<path d="M{cx-22},{t+6} Q{cx},{t} {cx+22},{t+8} L{cx+24},{t+120} L{cx-24},{t+120} Z" fill="{SHIRT}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<path d="M{cx-24},{t+118} L{cx-22},{t+250} L{cx+20},{t+250} L{cx+24},{t+118} Z" fill="{PANT}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<path d="M{cx-22},{t+22} L{cx-28},{t+92} L{cx-34},{t+190} L{cx-16},{t+190} L{cx-14},{t+22} Z" fill="{APRON}" stroke="{LINE}" stroke-width="1.5"/><line x1="{cx-14}" y1="{t+92}" x2="{cx+24}" y2="{t+92}" stroke="{APS}" stroke-width="4"/>')
    o.append(f'<path d="M{cx-4},{t+14} L{cx+6},{t+60} L{cx+4},{t+122}" stroke="{LINE}" stroke-width="1.2" fill="none"/><path d="M{cx},{t+10} Q{cx+12},{t+60} {cx+2},{t+120} L{cx+10},{t+128}" stroke="{SHS}" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="{cx+10}" cy="{t+130}" r="8" fill="{SKIN}" stroke="{LINE}" stroke-width="1.2"/>')
    o.append(f'<path d="M{cx-26},{t+250} l-4,10 l36,0 l-2,-10 Z" fill="{SHOE}"/>')
    o.append(f'<path d="M{cx-30},{cy+10} Q{cx-34},{cy-38} {cx+4},{cy-36} Q{cx+34},{cy-30} {cx+30},{cy+10} Q{cx+30},{cy+40} {cx+10},{cy+48} Q{cx-24},{cy+50} {cx-30},{cy+10} Z" fill="{SKIN}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<path d="M{cx+30},{cy+12} l6,6 l-6,3" fill="{SKIN}" stroke="{LINE}" stroke-width="1.2"/>')
    o.append(f'<path d="M{cx-36},{cy+12} Q{cx-44},{cy-50} {cx+8},{cy-46} Q{cx+40},{cy-40} {cx+34},{cy-6} Q{cx+20},{cy-20} {cx+6},{cy-16} Q{cx-10},{cy-10} {cx-14},{cy+30} Q{cx-30},{cy+60} {cx-40},{cy+70} Z" fill="{HAIR}" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'<ellipse cx="{cx+18}" cy="{cy+8}" rx="4.5" ry="7.5" fill="{EYE}" stroke="{LINE}" stroke-width="1.2"/><circle cx="{cx+17}" cy="{cy+5}" r="1.5" fill="#fff"/><path d="M{cx+18},{cy+30} q5,1 8,-1" stroke="{LINE}" stroke-width="1.6" fill="none"/>')
    o.append(f'<path d="M{cx-14},{cy-26} a8,8 0 1,0 12,-8 a6,6 0 1,1 -12,8 Z" fill="{GOLD}" stroke="{LINE}" stroke-width="1"/>')  # 옆모습(인물의 오른쪽 면)
    return "".join(o)
W,H=1200,560
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#d9dce2"/>']
svg.append(front(140)); svg.append(side(330)); svg.append(back(520))
svg.append(f'<rect x="680" y="24" width="250" height="250" rx="10" fill="#e8eaee"/>'); svg.append('<clipPath id="cp"><rect x="680" y="24" width="250" height="250" rx="10"/></clipPath><g clip-path="url(#cp)">'+head_front(805,140,1.75,"calm")+'</g>')
for k,(e,x) in enumerate((("smile",740),("surprise",855),("calm",970))):
    svg.append(f'<rect x="{x-55}" y="300" width="110" height="140" rx="10" fill="#e8eaee"/>'); svg.append(head_front(x,370,1.0,e))
for k,c in enumerate([HAIR,HAIRD,EYE,GOLD,APRON,SHIRT,PANT,SHOE,SKIN]):
    svg.append(f'<rect x="{1080}" y="{24+k*56}" width="80" height="46" fill="{c}" stroke="#7a828c"/>')
svg.append('</svg>')
open('/tmp/nb/newbie_sheet.svg','w').write("".join(svg))
