# 把 DSTC 範本（dst-27fw-main-order 的 index.html，複製成 index.html.dstc_base）改成 DAKINE S28/F28 版 index.html。
# DSTC 範本有新功能要同步時：重新複製 base 再跑一次，逐條核對失敗的取代。參考 2xu-h227-order/tools/adapt_from_dstc.py。
import re, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'tools')
from dk_series import SHEET_INTRO
s = open(R + 'index.html.dstc_base').read()
FAIL = []
def rep(a, b, cnt=None, regex=False):
    global s
    n = len(re.findall(a, s)) if regex else s.count(a)
    if n == 0 or (cnt is not None and n != cnt):
        FAIL.append((n, a[:110])); return
    s = re.sub(a, b, s) if regex else s.replace(a, b)
def cut(start, end, new=''):
    global s
    try: i = s.index(start); j = s.index(end, i) + len(end)
    except ValueError: FAIL.append(('cut', start[:80])); return
    s = s[:i] + new + s[j:]

# --- 標題、品牌、色系（DAKINE 炭黑＋鏽橘） ---
rep('<title>DESCENTE 27FW 正式訂貨（27Q3Q4）</title>', '<title>DAKINE S28/F28 線上訂貨</title>', 1)
rep('/* DSTC filter: four levels, four shapes */', '/* DAKINE：沿用 DSTC 篩選版面 */', 1)
rep('--acc:#0b57c2; --acc-ink:#ffffff; --acc-soft:#e1ecfb;', '--acc:#a63a17; --acc-ink:#ffffff; --acc-soft:#f6e3db;', 1)
rep('--brand:#0a3f94; --brand-ink:#ffffff; --brand-2:#072d6c;', '--brand:#1d1d1b; --brand-ink:#ffffff; --brand-2:#000000;', 1)
rep('--acc:#6aa5f5; --acc-ink:#0b1019; --acc-soft:#16294a;', '--acc:#e0703f; --acc-ink:#140c08; --acc-soft:#3a2117;', 2)
rep('--brand:#14408c; --brand-ink:#ffffff; --brand-2:#0c2b61;', '--brand:#1d1d1b; --brand-ink:#ffffff; --brand-2:#000000;', 2)
rep(':root{--heat:#0b57c2;--btn-pri:#0b57c2;--btn-sec-bg:#eef4fd;--btn-sec-bd:#0b57c2;--btn-sec-fg:#0b57c2}', ':root{--heat:#a63a17;--btn-pri:#a63a17;--btn-sec-bg:#f8ece6;--btn-sec-bd:#a63a17;--btn-sec-fg:#a63a17}', 1)
rep('--heat:#3f7fd9;--btn-pri:#1f5bb5;--btn-sec-bg:#16294a;--btn-sec-bd:#3f7fd9;--btn-sec-fg:#cfe0fb', '--heat:#e0703f;--btn-pri:#c25a2c;--btn-sec-bg:#3a2117;--btn-sec-bd:#e0703f;--btn-sec-fg:#f7d9cb')
rep("const OV_COL=['#0a3f94','#3f7fd9','#8fb8ee','#c9dcf6',", "const OV_COL=['#1d1d1b','#a63a17','#e0703f','#f2b79b',", 1)
rep('#0a3f94', '#1d1d1b'); rep('FF0A3F94', 'FF1D1D1B')
rep('<img class="whl-logo" src="https://emerswhl-restock.surge.sh/brand/logo-full.png" alt="EMERS-WHL TW"><span class="whl-sep" aria-hidden="true"></span><b>DESCENTE</b><span>27FW 正式訂貨</span>',
    '<img class="whl-logo" src="https://emerswhl-restock.surge.sh/brand/logo-full.png" alt="EMERS-WHL TW"><span class="whl-sep" aria-hidden="true"></span><b>DAKINE</b><span>S28 / F28 訂貨</span>', 1)
rep('DESCENTE 業務', 'DAKINE 業務')

# --- 移除過往參考 UI、商品圖下載（ZIP 依 DSTC 品號，DAKINE 沒有） ---
cut('    <div class="dnote" id="refnote">', '</details></div>\n')
cut('      <div class="lv lv-rg">', '</div></div>\n')
cut('        <label class="toggle"><input type="checkbox" id="hotsort">', '</label>\n')
rep("$('#hotsort').addEventListener('change',e=>{ S.hot=e.target.checked; renderList(); toListTop(); });\n", '', 1)
rep("document.getElementById('rgs').addEventListener('click',e=>{ const b=e.target.closest('[data-rg]'); if(b) setRefReg(b.dataset.rg); });\n", '', 1)

# --- 字串、key、前綴 ---
rep('dstc-27fw-', 'dk-s28-')
rep("'dstc-admin',", "'dstc-admin','dk-admin',", 1)
rep("'dstc-", "'dk-")
rep('DSTC27-', 'DK28-')
rep('DESCENTE 27FW 27Q3Q4', 'DAKINE S28/F28'); rep('DESCENTE_27Q3Q4', 'DAKINE_S28F28'); rep('DESCENTE 27Q3Q4', 'DAKINE S28/F28')
rep('韓幣 MSRP(₩)', '原廠 MSRP(USD)'); rep('韓幣金額(₩)', '原廠 MSRP 金額(USD)')
rep('金額暫以韓幣 MSRP（₩）計，台灣定價待定', '金額暫以原廠 MSRP（USD）計，台灣定價待定')

# --- 資料檔 ---
rep('<script src="pc.js?v=20261118d"></script>\n', '', 1)
rep('<script src="ref.js?v=20261119u"></script>\n', '', 1)
rep('<script src="rp.js?v=20261123b"></script>\n', '', 1)
rep(r'<script src="config\.js\?v=[^"]*"></script>', '<script src="config.js?v=VER"></script>', 1, True)
rep(r'<script src="data\.js\?v=[^"]*"></script>', '<script src="data.js?v=VER"></script>', 1, True)
rep(r'<script src="imgs\.js\?v=[^"]*"></script>', '<script src="imgs.js?v=VER"></script>', 1, True)
rep(r'<script src="story\.js\?v=[^"]*"></script>', '<script src="story.js?v=VER"></script>', 1, True)
rep('window.DST_STORY', 'window.DK_STORY')

# --- 一款一卡：同款各色用 grp 分組（DAKINE 很多款原廠還沒給款號，不能用 style 分組） ---
rep('data-unit="${esc(it.style)}"', 'data-unit="${esc(it.grp)}"')
rep("function unitsOf(items){ const m=new Map(); items.forEach(it=>{ if(!m.has(it.style)) m.set(it.style,[]); m.get(it.style).push(it); }); return [...m.values()]; }",
    "function unitsOf(items){ const m=new Map(); items.forEach(it=>{ if(!m.has(it.grp)) m.set(it.grp,[]); m.get(it.grp).push(it); }); return [...m.values()]; }", 1)
rep('rerenderUnit(BY[id].style)', 'rerenderUnit(BY[id].grp)')
rep('ITEMS.filter(x=>x.style===it.style)', 'ITEMS.filter(x=>x.grp===it.grp)')

# --- 分頁、大類、性別 ---
rep("const SHEETS = ['NEO-ARCHIVE','TRAINING','RUNNING','INSPIRED','SNOW','WOMENS SNOW','PREMIUM TECH ESSENTIAL','WOMENS','ACC 配件','FTW RUNNING','FTW MOVEWEAR'];",
    "const SHEETS = ['生活系列','Value Channel','旅行箱袋','帽款','衝浪','單車'];", 1)
rep("const TAB_ORDER = ['RUNNING','INSPIRED','TRAINING','SNOW','WOMENS SNOW','PREMIUM TECH ESSENTIAL','WOMENS','ACC 配件','NEO-ARCHIVE','FTW RUNNING','FTW MOVEWEAR'];", "const TAB_ORDER = SHEETS.slice();", 1)
rep("const MONTH_ORDER = ['5月','6月','7月','8月','9月','10月','11月','12月'];", "const MONTH_ORDER = ['SP28','FA28'];", 1)
rep("const CG_ORDER=['上身','下身','配件','鞋類']; const GEN_ORDER=['男','女','中性'];",
    "const CG_ORDER=['後背包','腰包／斜背','托特／旅行袋','行李箱','小物收納','帽款','衝浪配件','單車裝備']; const GEN_ORDER=['中性','女'];", 1)
rep("function cgOf(i){ return i.div==='FTW'?'鞋類':i.div==='ACC'?'配件':i.part==='bottom'?'下身':'上身'; }", "function cgOf(i){ return i.cg||'衝浪配件'; }", 1)
rep("let S = {sheet:'TRAINING',", "let S = {sheet:'生活系列',", 1)

# --- 系列介紹 ---
i = s.find('const SHEET_INTRO={'); j = s.find('const SXV=', i)
if i < 0 or j < 0: FAIL.append(('cut', 'SHEET_INTRO'))
else:
    js = 'const SHEET_INTRO={\n' + ',\n'.join(" %r:{t:%r,k:%r}" % (k, v[0], v[1]) for k, v in SHEET_INTRO.items()) + '\n};\nconst THEME_KEY={};\nconst SERIES_HERO={};\nconst SERIES_IMG={};\n'
    s = s[:i] + js + s[j:]
rep('<span>系列介紹（原廠 27Q3Q4 Convention Sheet）</span>', '<span>系列介紹（依原廠 S28/F28 型錄整理）</span>', 1)

# --- 尺寸：每款各自一組（run＝grp），同款各色共用格子 ---
i = s.find("const SHOE=[];"); j = s.find("const SIZE_COLS={};", i)
if i < 0 or j < 0: FAIL.append(('cut', 'SHOE'))
else:
    s = s[:i] + r'''const SZ_ORDER=['FREE SIZE','XS','S','M','L','XL','XXL','M/L','L/XL','Small','Large',`5'2"`,`5'8"`,`6'0"`,`6'3"`,`6'6"`,`7'0"`,`7'6"`,`8'0"`,`8'6"`,`9'2"`,`9'6"`,`10'2"`,`11'0"`];
const RUNS={}; ITEMS.forEach(i=>{ const r=RUNS[i.run]=RUNS[i.run]||[]; i.sizes.forEach(z=>{ if(!r.includes(z)) r.push(z); }); }); for(const k in RUNS) RUNS[k].sort((a,b)=>SZ_ORDER.indexOf(a)-SZ_ORDER.indexOf(b));
const SZ_NUM={};
''' + s[j:]

# --- 卡片文字：DAKINE 沒有尺寸參考前季、實體圖 ---
rep("・台灣定價待定・尺寸待更新（目前參考前季）", "・台灣定價待定")
rep("<div class=\"share\">尺寸待更新（目前參考前季）${(it.photos||[]).length?'':'・實體圖待更新'}</div>", "")
rep("${its.some(x=>!(x.photos||[]).length)?'・實體圖待更新':''}", "")
rep("const hay=[i.zh,i.en,i.ko,i.style,i.sku,i.color,i.cc,i.cat,i.theme]", "const hay=[i.zh,i.en,i.style,i.sku,i.color,i.cc,i.cat,i.theme,i.sheet]", 1)
rep('。web=true 時不出現任何韓幣字樣', '。web=true 時不出現任何外幣字樣', 1)

open(R + 'index.html', 'w').write(s)
print('FAIL', len(FAIL)); [print(' ', f) for f in FAIL]

# --- 資料待更新說明（第二段，讀剛寫出的檔再改） ---
s = open(R + 'index.html').read(); FAIL = []
i = s.find('function dataNotes(web){'); j = s.find('\n}\n', i) + 3
s = s[:i] + r'''function dataNotes(web){
  const noNo=new Set(ITEMS.filter(i=>!i.style||i.style==='待原廠提供').map(i=>i.grp)).size, nG=new Set(ITEMS.map(i=>i.grp)).size;
  const nWarn=ITEMS.filter(i=>/確認/.test(i.note||'')).length;
  const L=[web?'台灣定價待定':'台灣定價待定：本訂單本暫附「原廠 MSRP(USD)」與「原廠 MSRP 金額(USD)」欄位（型錄零售價），僅供下單參考，台灣定價確定後另行通知',
    '上市季別：SP28＝2028 春、FA28＝2028 秋（型錄 F 標記為秋季色），實際到貨月份待原廠確認',
    `款號：${noNo}／${nG} 款原廠型錄尚未提供款號，標「待原廠提供」`,
    '款式圖：取自原廠 S28/F28 型錄；實體圖待原廠提供',
    '商品說明：依原廠型錄與過往同系列說明整理成中文'];
  if(nWarn) L.push(`備註：${nWarn} 款色有待原廠確認事項（色名、SKU），寫在卡片與訂單本「備註」`);
  return L;
}
''' + s[j:]
open(R + 'index.html', 'w').write(s)

# --- 大類圖示（第三段） ---
s = open(R + 'index.html').read()
i = s.find(" '上身':'<svg"); j = s.find("</svg>'};", i) + len("</svg>'};")
P = lambda d: '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>'
ic = {
 '後背包': P('<path d="M8 6V5a4 4 0 0 1 8 0v1"/><rect x="5" y="6" width="14" height="15" rx="3"/><path d="M9 13h6v4H9z"/>'),
 '腰包／斜背': P('<path d="M3 12h18"/><rect x="6" y="9" width="12" height="7" rx="3"/>'),
 '托特／旅行袋': P('<path d="M5 9h14l-1 11H6z"/><path d="M9 9V6a3 3 0 0 1 6 0v3"/>'),
 '行李箱': P('<rect x="6" y="6" width="12" height="13" rx="2"/><path d="M10 6V3h4v3M9 22v-3M15 22v-3"/>'),
 '小物收納': P('<rect x="4" y="8" width="16" height="9" rx="2"/><path d="M4 11h16"/>'),
 '帽款': P('<path d="M4 15a8 8 0 0 1 16 0z"/><path d="M12 15h9"/>'),
 '衝浪配件': P('<path d="M12 2c4 4 5 10 0 20-5-10-4-16 0-20z"/><path d="M12 7v10"/>'),
 '單車裝備': P('<circle cx="6" cy="16" r="4"/><circle cx="18" cy="16" r="4"/><path d="M6 16l4-8h5l3 8M10 8l4 8"/>'),
}
s = s[:i] + ',\n'.join(" %r:'%s'" % (k, v) for k, v in ic.items()) + '};' + s[j:]
open(R + 'index.html', 'w').write(s)

# --- 商品圖 ZIP（第四段） ---
s = open(R + 'index.html').read(); FAIL = []
rep("const IMG_ROOT='DST 27FW Main Order';", "const IMG_ROOT='DAKINE S28F28 商品圖';", 1)
rep("base=fsName(it.sku||it.id);", "base=fsName([it.style&&it.style!=='待原廠提供'?it.style:'',it.en,it.color].filter(Boolean).join(' '));", 1)
rep("`DST 27FW ${fsName(sh)} 商品圖.zip`", "`DAKINE S28F28 ${fsName(sh)} 商品圖.zip`", 1)
rep("高清圖約 630MB", "款式圖約 SIZEMB", 1)
rep("高清原圖，檔名＝品號；依系列／男女中性分資料夾（ZIP）", "型錄款式圖，檔名＝款號＋品名＋顏色；依分頁分資料夾（ZIP）", 1)
rep("fsName(it.sheet),fsName(it.gen||'中性'),f.n", "fsName(it.sheet),f.n", 1)
open(R + 'index.html', 'w').write(s)
print('FAIL4', FAIL)

# --- 下單分析大類、Excel 欄名、說明文字（第五段） ---
s = open(R + 'index.html').read(); FAIL = []
rep("// 這季目錄都是服裝。大類依品類，跟三個分頁不同：羽絨分頁裡的外套和背心會分開算。\nconst AN_GROUPS=[['上衣',['短袖T恤','長袖T恤','短袖POLO衫','長袖POLO衫']],['外套',['羽絨外套','輕量羽絨外套','外套']],['背心',['羽絨背心','背心']],['長褲',['長褲']]];",
    "// DAKINE：大類跟網頁一樣（後背包、腰包／斜背…）\nconst AN_GROUPS=CG_ORDER.map(g=>[g,[]]);", 1)
rep("  if(!it) return '找不到商品';\n  const cat=String(it.cat||'');", "  if(!it) return '找不到商品';\n  return cgOf(it);\n  const cat=String(it.cat||'');", 1)
rep("notes?'這季目錄都是服裝，沒有配件和鞋。上衣是 T 恤和 POLO；外套含羽絨外套、輕量羽絨和 GORE-TEX 外套；背心含羽絨背心。':''", "notes?'大類跟網頁一樣：後背包、腰包／斜背、托特／旅行袋、行李箱、小物收納、帽款、衝浪配件、單車裝備。':''", 1)
rep("'這季目錄都是服裝，沒有配件和鞋。大類依品類：上衣是 T 恤和 POLO，外套含羽絨外套、輕量羽絨和 GORE-TEX 外套，背心含羽絨背心。款色是款號加顏色；", "'大類跟網頁一樣：後背包、腰包／斜背、托特／旅行袋、行李箱、小物收納、帽款、衝浪配件、單車裝備。款色是款號加顏色；", 1)
rep("系列取商品資料的系列欄，寫成「產品線｜主題」，例如 PREMIUM TECH ESSENTIAL｜TOUGH、SNOW｜CANON。訂貨窗口不另外拆開。沒有系列欄的款，改用主題。", "系列取型錄的系列名稱，例如 CAMPUS 2.0、SURF LEASHES。", 2)
rep("｜台灣定價待定、尺寸參考前季等「資料待更新說明」見「總表」G 欄。", "｜台灣定價待定等「資料待更新說明」見「總表」G 欄。", 1)
rep("'品類','性別','款號','中文品名','英文品名','顏色','色號','色碼 SKU','Icon','布料','系列／尺寸','商品概述','商品細節','材質與科技','備註',", "'品類','性別','款號','中文品名','英文品名','顏色','色號','色碼 SKU','Icon','布料','型錄頁／系列','商品概述','商品細節','系列介紹','備註',", 1)
rep("const FIXED=['KEY','No.','款式圖','實體圖','主題','Drop',", "const FIXED=['KEY','No.','款式圖','實體圖','系列','季別',", 1)
rep("'主題':16,'Drop':9,", "'系列':16,'季別':9,", 1)
rep("'系列／尺寸':22,", "'型錄頁／系列':22,", 1)
rep("'材質與科技':26,", "'系列介紹':30,", 1)
open(R + 'index.html', 'w').write(s)
print('FAIL5', FAIL)
s = open(R + 'index.html').read(); FAIL = []
rep("const SKIP=/MSRP|", "const SKIP=/MSRP|季別|USD|", 1)
open(R + 'index.html', 'w').write(s); print('FAIL6', FAIL)
# 版本號
import time
s = open(R + 'index.html').read().replace('?v=VER', '?v=' + time.strftime('%Y%m%d%H%M'))
mb = sum(os.path.getsize(R + 'big/' + f) for f in os.listdir(R + 'big')) // 1048576 + 1
s = s.replace('款式圖約 SIZEMB', f'款式圖約 {mb}MB')
open(R + 'index.html', 'w').write(s)
