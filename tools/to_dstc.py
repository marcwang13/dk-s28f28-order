# 把 SDR 格式的 data.js（tools 外的 build_data.py 產生）轉成 DSTC 架構用的欄位：一款一卡（grp）、系列介紹（tech）、大類（cg）、原廠 MSRP（price，網頁不顯示）
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'tools')
from dk_series import SERIES
src = open(R + 'data.js').read()
d = json.loads(src[src.index('=') + 1:].strip().rstrip(';'))
CG = {'後背包': '後背包', '單車背包': '後背包', '腰包': '腰包／斜背', '斜背包': '腰包／斜背', '單車腰包': '腰包／斜背',
      '托特包': '托特／旅行袋', '旅行袋': '托特／旅行袋', '衝浪包': '托特／旅行袋', '防水袋': '托特／旅行袋', '行李箱': '行李箱',
      '收納包': '小物收納', '便當袋': '小物收納', '卡夾零錢包': '小物收納', '錢包': '小物收納', '盥洗包': '小物收納', '吊飾': '小物收納',
      '帽款': '帽款', '衝浪帽': '帽款'}
def cg(c):
    if c in CG: return CG[c]
    if c in ('安全帽', '手套', '護具', '護目鏡', '護目鏡配件', '水袋配件', '單車配件', '配件', '單車攜車配件'): return '單車裝備'
    return '衝浪配件'
for x in d:
    x['grp'] = x['id'].rsplit('-', 1)[0]
    x['run'] = x['grp']; x['part'] = 'top'; x['div'] = 'ACC'; x['cg'] = cg(x['cat'])
    t, k = SERIES.get(x['theme'], ('', ''))
    x['tech'] = f"{x['theme']}：{t}" + (f"主打：{k}" if k else '')
    m = x.get('msrp')
    if isinstance(m, dict):
        x['price'] = min(m.values())
        add = '原廠 MSRP 依尺寸：' + ' / '.join(f'{z} ${p}' for z, p in m.items())
        if add not in (x.get('note') or ''): x['note'] = '；'.join(filter(None, [x.get('note', ''), add]))
    else:
        x['price'] = m
    if x.get('icon') == 'NEW': x['icon'] = 'NEW 新款'
    x['drop'] = x['mon']
open(R + 'data.js', 'w').write('// DAKINE S28/F28 商品資料（%d 款色），由型錄轉錄產生；price＝原廠 MSRP(USD)，網頁不顯示，只放在 Excel／CSV。\nwindow.SDR_ITEMS=' % len(d) + json.dumps(d, ensure_ascii=False) + ';\n')
print(len(d), len({x['grp'] for x in d}))
