#!/usr/bin/env python3
"""fonts/ の4ファイルを作り直すスクリプト（サイトに文字を足したときに使います）。

使い方:
  pip install fonttools brotli
  1) 元のフォント（OFLライセンス）を、このフォルダの外の作業場所に置く
     - ShipporiMincho-Regular.ttf
     - CormorantGaramond[wght].ttf
     - CormorantGaramond-Italic[wght].ttf
     - Jost[wght].ttf
     いずれも https://github.com/google/fonts の ofl/ 以下にあります。
  2) python3 tools/subset_fonts.py <元フォントを置いたフォルダ>

index.html に出てくる文字だけを残して、fonts/*.woff2 を上書きします。
注意: 「→」と「―」は、これまでどおり日本語フォント（Shippori Mincho）で描くため、
      英字フォント側からは外しています（外さないと矢印や長いダッシュの形が変わります）。
"""
import os
import sys
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else '.'

used = set(open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read())


def rng(a, b):
    return set(chr(c) for c in range(a, b))


ascii_latin1 = rng(0x20, 0x7F) | rng(0xA0, 0x100)
jp_safe = ascii_latin1 | rng(0x2010, 0x2028) | rng(0x2030, 0x203B) | rng(0x3000, 0x3100) | rng(0xFF01, 0xFF5F) | set('・ー〜…※→←↑↓×÷★☆♪')
latin_safe = ascii_latin1 | rng(0x2010, 0x2015) | rng(0x2016, 0x2028) | rng(0x2030, 0x203B)


def build(src, out, chars, layout, instance=None):
    font = TTFont(os.path.join(SRC, src))
    if instance:
        font = instancer.instantiateVariableFont(font, instance)
    opt = subset.Options()
    opt.flavor = 'woff2'
    opt.layout_features = layout
    opt.name_IDs = [0, 1, 2, 3, 4, 6, 13, 14]
    opt.hinting = False
    opt.desubroutinize = True
    sub = subset.Subsetter(opt)
    sub.populate(text=''.join(chars))
    sub.subset(font)
    font.flavor = 'woff2'
    path = os.path.join(ROOT, 'fonts', out)
    font.save(path)
    print(out, os.path.getsize(path) // 1024, 'KB')


latin_chars = (used - {'→', '―'}) | latin_safe
build('ShipporiMincho-Regular.ttf', 'shippori-mincho-400.woff2', used | jp_safe, ['kern', 'locl', 'ccmp'])
build('CormorantGaramond[wght].ttf', 'cormorant-garamond-400.woff2', latin_chars, ['*'], {'wght': 400})
build('CormorantGaramond-Italic[wght].ttf', 'cormorant-garamond-400-italic.woff2', latin_chars, ['*'], {'wght': 400})
build('Jost[wght].ttf', 'jost-400.woff2', latin_chars, ['*'], {'wght': 400})
