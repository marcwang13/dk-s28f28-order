# DSTC 收單程式（apps-script/Code.gs.dstc_base）→ DAKINE S28/F28 版 apps-script/Code.gs
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
s = open(R + 'apps-script/Code.gs.dstc_base').read()
for a, b in [('DESCENTE 27FW 正式訂貨', 'DAKINE S28/F28 線上訂貨'), ('DESCENTE_27Q3Q4', 'DAKINE_S28F28'), ('DESCENTE 業務', 'DAKINE 業務'),
             ('DESCENTE 台灣', 'DAKINE 台灣'), ('#0a3f94', '#1d1d1b'), ('韓國參考價(₩)', '原廠 MSRP(USD)'), ('參考金額 ₩', '原廠 MSRP 參考金額 $'), ('｜₩${', '｜US$${')]:
    assert a in s, a; s = s.replace(a, b)
s = s.replace("const SIZE_ORDER = ['XXS', 'XS', 'S', 'M', 'L', 'XL', '2XL', 'XXL', '3XL', '4XL', 'FREE', 'FREE SIZE', 'F'];",
  "const SIZE_ORDER = ['FREE SIZE', 'XS', 'S', 'M', 'L', 'XL', 'XXL', 'M/L', 'L/XL', 'Small', 'Large', `5'2\"`, `5'8\"`, `6'0\"`, `6'3\"`, `6'6\"`, `7'0\"`, `7'6\"`, `8'0\"`, `8'6\"`, `9'2\"`, `9'6\"`, `10'2\"`, `11'0\"`];")
left = [m for m in ['DESCENTE', '₩', '27Q3Q4'] if m in s]
print('left:', left, [l[:120] for l in s.split('\n') if any(m in l for m in left)][:8])
open(R + 'apps-script/Code.gs', 'w').write(s)
