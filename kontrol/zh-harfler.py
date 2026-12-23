#!/usr/bin/env python3
# 中文单线手写笔迹数据：从文楷字体 (LXGW WenKai, SIL OFL) 的字形渲染图里细化取骨架，转成折线。
# 输出 src/yazi/zh-harfler.json: { 字: ["x,y x,y ...", ...] }，单位 em，原点=字的左端基线（y 向上）。
#   python3 kontrol/zh-harfler.py             重新生成
#   python3 kontrol/zh-harfler.py --onizleme  另存一张检查图到 _on/zh-harfler-onizleme.png
import json, math, os, re, sys, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def yazi_yolu():
    for p in [os.path.expanduser('~/Library/Fonts/LXGWWenKai-Bold.ttf')] + glob.glob('/Users/*/Library/Fonts/LXGWWenKai*.ttf'):
        if os.path.exists(p): return p
    raise SystemExit('LXGW WenKai Bold font not found (fc-match "LXGW WenKai")')
FONT = yazi_yolu()
S = 256
PAD = 48

def metin_harfleri():
    """cince.js 里的所有非 ASCII 可见字符（汉字与全角标点）。"""
    s = open(os.path.join(KOK, 'src/cekirdek/cince.js'), encoding='utf-8').read()
    return sorted({c for c in s if ord(c) > 127 and not c.isspace()})

def zhang_suen(img):
    a = np.pad(img.astype(bool).astype(np.uint8), 1)
    while True:
        degis = False
        for step in (0, 1):
            p = a[1:-1, 1:-1]
            P2 = a[:-2, 1:-1]; P3 = a[:-2, 2:]; P4 = a[1:-1, 2:]; P5 = a[2:, 2:]
            P6 = a[2:, 1:-1]; P7 = a[2:, :-2]; P8 = a[1:-1, :-2]; P9 = a[:-2, :-2]
            B = P2 + P3 + P4 + P5 + P6 + P7 + P8 + P9
            seq = [P2, P3, P4, P5, P6, P7, P8, P9, P2]
            A = sum(((seq[i] == 0) & (seq[i + 1] == 1)).astype(np.uint8) for i in range(8))
            if step == 0:
                c = (P2 * P4 * P6 == 0) & (P4 * P6 * P8 == 0)
            else:
                c = (P2 * P4 * P8 == 0) & (P2 * P6 * P8 == 0)
            sil = (p == 1) & (B >= 2) & (B <= 6) & (A == 1) & c
            if sil.any():
                a[1:-1, 1:-1][sil] = 0; degis = True
        if not degis: break
    return a[1:-1, 1:-1].astype(bool)

NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

def yollar(sk):
    """骨架像素图 -> 折线列表（像素坐标）。节点=度!=2 的像素；闭合环单独处理。"""
    pts = set(map(tuple, np.argwhere(sk)))
    # 8 邻域里，斜边若被横/竖邻点“短路”就不算边：否则每个楼梯拐角都会被误判成节点
    komsu = {p: [ (p[0]+dy, p[1]+dx) for dy, dx in NB
                 if (p[0]+dy, p[1]+dx) in pts and not (dy and dx and ((p[0]+dy, p[1]) in pts or (p[0], p[1]+dx) in pts)) ] for p in pts}
    dugum = {p for p in pts if len(komsu[p]) != 2}
    gezildi = set(); yollar_ = []
    def kenar(a, b): return (a, b) if a < b else (b, a)
    def yuru(bas, nxt):
        yol = [bas, nxt]; gezildi.add(kenar(bas, nxt)); prev, cur = bas, nxt
        while cur not in dugum or len(yol) == 2 and cur in dugum and cur == bas:
            if cur in dugum: break
            ad = [n for n in komsu[cur] if n != prev and kenar(cur, n) not in gezildi]
            if not ad: break
            nxt = ad[0]; gezildi.add(kenar(cur, nxt)); yol.append(nxt); prev, cur = cur, nxt
        return yol
    for node in sorted(dugum):
        for nb in komsu[node]:
            if kenar(node, nb) in gezildi: continue
            yollar_.append(yuru(node, nb))
    # 孤立像素（冒号之类的点会细化成一个像素）
    for p in sorted(pts):
        if len(komsu[p]) == 0: yollar_.append([p])
    # 闭合环
    for p in sorted(pts):
        if p in dugum: continue
        if all(kenar(p, n) in gezildi for n in komsu[p]): continue
        nb = next(n for n in komsu[p] if kenar(p, n) not in gezildi)
        yol = [p]; gezildi.add(kenar(p, nb)); prev, cur = p, nb
        while cur != p:
            yol.append(cur)
            ad = [n for n in komsu[cur] if n != prev and kenar(cur, n) not in gezildi]
            if not ad: break
            nxt = ad[0]; gezildi.add(kenar(cur, nxt)); prev, cur = cur, nxt
        yollar_.append(yol)
    return yollar_

def rdp(P, eps):
    if len(P) < 3: return P
    A, B = P[0], P[-1]; dx, dy = B[0]-A[0], B[1]-A[1]; L = math.hypot(dx, dy)
    if L < 1e-9:
        d = [math.hypot(p[0]-A[0], p[1]-A[1]) for p in P]
    else:
        d = [abs(dx*(A[1]-p[1]) - (A[0]-p[0])*dy)/L for p in P]
    i = max(range(len(d)), key=lambda k: d[k])
    if d[i] > eps:
        return rdp(P[:i+1], eps)[:-1] + rdp(P[i:], eps)
    return [A, B]

def yumusat(P):
    if len(P) < 3: return P
    return [P[0]] + [[(P[i-1][0]+2*P[i][0]+P[i+1][0])/4, (P[i-1][1]+2*P[i][1]+P[i+1][1])/4] for i in range(1, len(P)-1)] + [P[-1]]

def cikar(ch, font):
    W = S + 2*PAD; H = S + 2*PAD
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    base = PAD + int(S * 1.05); org = PAD
    d.text((org, base), ch, font=font, fill=255, anchor='ls')
    a = np.array(im) > 110
    if not a.any(): return None
    sk = zhang_suen(a)
    yollar_ = yollar(sk)
    # 度：用来剪掉细化在交叉处生出的短毛刺；独立的点（度 0）不剪
    pts = set(map(tuple, np.argwhere(sk)))
    def derece(p):
        return sum(1 for dy, dx in NB if (p[0]+dy, p[1]+dx) in pts and not (dy and dx and ((p[0]+dy, p[1]) in pts or (p[0], p[1]+dx) in pts)))
    cikti = []
    for Y in yollar_:
        n = len(Y)
        if n == 1:   # 一个点：画一小段来回，像落下的粉笔点
            y, x = Y[0]; Y = [(y, x-3), (y-1, x), (y, x+3), (y+1, x)]
        uz = sum(math.hypot(Y[i][0]-Y[i-1][0], Y[i][1]-Y[i-1][1]) for i in range(1, len(Y)))
        d0, d1 = derece(Y[0]), derece(Y[-1])
        if uz < 11 and (d0 >= 3 or d1 >= 3 or (d0 == 0 and d1 == 0)): continue   # 交叉处的毛刺（独立的小点是度 0，单独保留）
        P = [(float(x), float(y)) for y, x in Y]
        P = yumusat(P)
        P = rdp(P, 0.55)
        # 方向：从上往下；同高从左往右
        if P[-1][1] < P[0][1] - 0.8 or (abs(P[-1][1]-P[0][1]) <= 0.8 and P[-1][0] < P[0][0] - 0.8):
            P = P[::-1]
        cikti.append(((P[0][1], min(p[0] for p in P), P[0][0]), P))
    # 书写顺序：先上后下、先左后右
    cikti.sort(key=lambda q: (round(q[0][0] / 26.0), q[0][2], q[0][0]))
    out = []
    for _, P in cikti:
        out.append(' '.join(f'{(p[0]-org)/S:.3f},{(base-p[1])/S:.3f}' for p in P))
    return out

def main():
    harfler = metin_harfleri(); font = ImageFont.truetype(FONT, S)
    veri = {}; eksik = []
    for ch in harfler:
        if ch.isspace(): continue
        o = cikar(ch, font)
        if not o: eksik.append(ch); continue
        veri[ch] = o
    hedef = os.path.join(KOK, 'src/yazi/zh-harfler.json')
    with open(hedef, 'w', encoding='utf-8') as f: json.dump(veri, f, ensure_ascii=False, separators=(',', ':'))
    n = sum(len(v) for v in veri.values()); print(f'{len(veri)} 字, {n} 笔, {os.path.getsize(hedef)//1024} KB' + (f', 缺字: {"".join(eksik)}' if eksik else ''))
    if '--onizleme' in sys.argv:
        import cv2
        sec = [c for c in harfler if c not in '，。：？！、；（）—…“”'][:36]
        imgs = []
        for ch in sec:
            a = np.zeros((S*2, S*2, 3), np.uint8)
            im = Image.new('L', (S+2*PAD, S+2*PAD), 0); ImageDraw.Draw(im).text((PAD, PAD + int(S*1.05)), ch, font=font, fill=255, anchor='ls')
            g = np.array(im); a = np.dstack([g, g, g])
            for s in veri.get(ch, []):
                P = [tuple(map(float, p.split(','))) for p in s.split()]
                Q = np.array([[(x*S)*1 + PAD, PAD + int(S*1.05) - y*S] for x, y in P], np.int32)
                cv2.polylines(a, [Q.reshape(-1, 1, 2)], False, (255, 70, 70), 2, cv2.LINE_AA)
            imgs.append(cv2.resize(a, (S, S)))
        row = np.concatenate(imgs, axis=1)
        os.makedirs(os.path.join(KOK, '_on'), exist_ok=True)
        cv2.imwrite(os.path.join(KOK, '_on/zh-harfler-onizleme.png'), row)
        print('_on/zh-harfler-onizleme.png')

if __name__ == '__main__': main()
