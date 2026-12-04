/* DAKINE S28/F28 季節商品資訊（依原廠 S28/F28 型錄整理）。
   只放商品本身的資訊，不放任何價格、銷售目標、折扣、內部時程。
   season = 季節商品面板（圖文版：卡片 pick 依條件自動帶該系列商品圖，sx 放系列圖路徑）（右上「季節商品資訊」按鈕）。 */
window.DK_STORY = {
  season: {
    title: 'S28／F28 季節商品資訊',
    lead: '這次型錄分三本：Adventure Lifestyle（生活包款、旅行箱袋、帽款、Value Channel）、Performance Surf（衝浪）、Performance Bike（越野單車）。生活包款以長銷系列改版為主，Campus、Verge、Heli、J-Connection 都進到 2.0；旅行線新增四輪行李箱和防潑水塗層版本。',
    sections: [
      {
        h: '上市季別',
        note: '各款實際季別以商品卡上的 SP28／FA28 為準；到貨月份待原廠確認。',
        table: {
          head: ['季別', '內容'],
          rows: [
            ['SP28（2028 春）', '生活包款主力色、旅行箱袋、帽款、Value Channel、衝浪與單車全系列'],
            ['FA28（2028 秋）', '型錄標 F 的秋冬限定色：Campus 2.0、Heli Daypack LT、J-Connection 2.0、Method 等加開配色']
          ]
        }
      },
      {
        h: '重點系列',
        cards: [
          { t: '生活包款', pick: [{ theme: "CAMPUS 2.0", n: 1 }, { theme: "VERGE 2.0", n: 1 }, { theme: "HELI DAYPACK LT", n: 1 }, { q: "j-connection", n: 1 }], b: [
            'Campus 2.0：品牌最長銷的後背包改版，34L／30L／24L／18L 四個尺寸，SP28 八色、FA28 再加四色。',
            'Verge 2.0：通勤、出差兩用，後背包 33L／25L 加週末托特。',
            'Heli Daypack LT：經典 Heli 野雪背包的輕量日用版，保留前方交叉彈力繩。',
            'J-Connection 2.0：後背包、卡夾、腰包、斜背包同一組配色，適合整組陳列。'
          ]},
          { t: '旅行箱袋', pick: [{ theme: "SPLIT FRANCHISE", n: 1 }, { theme: "NEO COATED TRAVEL", n: 1 }, { theme: "EQ DUFFLE", q: "旅行袋 3|旅行袋 5|旅行袋 7|duffle", n: 1 }], b: [
            'Split 系列：分層開口，像隨身帶一個置物櫃；這季有四輪行李箱 87L／48L 與登機箱。',
            'Neo Coated：Split 的防潑水塗層版本，表面好清潔。',
            'EQ 2.0 旅行袋：可收折圓筒袋，35L／50L／75L。'
          ]},
          { t: '衝浪', pick: [{ theme: "SURF TRACTION SIGNATURE", n: 1 }, { theme: "SURF LEASHES", n: 1 }, { theme: "MAYHEM X DAKINE", n: 2 }], b: [
            '止滑墊採可生物分解 Friendly Foam，3M 海洋級背膠；職業選手簽名款六位。',
            '腳繩分日常、大浪、長板／SUP／水翼、趴板四類，依浪況與板型挑選。',
            'Mayhem（Lost Surfboards）聯名：止滑墊、腳繩、網帽、背包、車架護墊。'
          ]},
          { t: '單車', pick: [{ theme: "BIKE HIP PACKS", n: 1 }, { theme: "BIKE BACKPACKS", n: 1 }, { theme: "BIKE HELMETS", n: 1 }, { theme: "BIKE GLOVES", n: 1 }], b: [
            'Hot Laps 2.0 腰包與 Drafter、Syncline 水袋背包是主力。',
            'Slayer 安全帽（MIPS／一般）與 D3O 護具、手套，女款與兒童款另列。'
          ]}
        ]
      }
    ],
    foot: '資料來源：DAKINE S28/F28 Adventure Lifestyle、Performance Surf、Performance Bike 型錄。'
  }
};
