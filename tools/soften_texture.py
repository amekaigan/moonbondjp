#!/usr/bin/env python3
"""キャラ絵の「細かい紙屑のような模様」を弱める。
形のふち・柄・顔は残し、色の面の細かいざらつきだけを、なめらかにした絵と元の絵を混ぜて弱める。
使い方: python3 tools/soften_texture.py 入力 出力   （STRENGTH で強さを調整。0=そのまま、1=消す）"""
import sys, cv2, numpy as np
STRENGTH = 0.6

def soften(img):
    smooth = cv2.edgePreservingFilter(img, flags=1, sigma_s=20, sigma_r=0.25)
    return cv2.addWeighted(smooth, STRENGTH, img, 1 - STRENGTH, 0)

if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    img = cv2.imread(src, cv2.IMREAD_COLOR)
    out = soften(img)
    ext = dst.rsplit('.', 1)[-1].lower()
    params = {'webp': [cv2.IMWRITE_WEBP_QUALITY, 82], 'jpg': [cv2.IMWRITE_JPEG_QUALITY, 85], 'png': []}[ext]
    cv2.imwrite(dst, out, params)
