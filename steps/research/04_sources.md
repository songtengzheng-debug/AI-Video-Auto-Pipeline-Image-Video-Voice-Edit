# 04 角色場景三視圖 — 參考來源總表（共查核 55 份：全文讀完 53 份、打不開 2 份）

> 狀態統計：**全文讀完 53 份**（新抓實讀 36 份＋沿用既有精讀 17 份；Midjourney 舊 Character Reference 連結已自動轉址至 Edit Model，不重複計數）、**部分讀 0 份**、**打不開 2 份**（HTTP 錯誤／空白頁，不計入 50 份門檻）、**付費未買 0 份**。

| 編號 | 網址 | 種類 | 狀態 | 精華一句 | 被採用的寫法 |
|---:|---|---|---|---|---|
| 01 | https://github.com/GenielabsOpenSource/style-consistency-ai/blob/main/skills/character-consistency/SKILL.md | GitHub Skill | 全文讀完（6,730字元） | 建立角色一致性分級階梯（文字錨點→單圖參考→多視角三視圖→多圖參考組合）。 | 鎖定「固定英文錨點句＋雙排三視圖」雙保險 |
| 02 | https://github.com/nigo-studio/ai-film-skills/blob/main/.claude/skills/character-consistency/SKILL.md | GitHub Skill | 全文讀完（7,347字元） | Step 0 先填固定角色卡（臉骨、髮線、特徵痣疤、衣料色號），後續鏡次逐字複用。 | 每個角色必附逐字鎖定英文錨點句 |
| 03 | https://github.com/divolleggett/character-consistency-skill/blob/main/SKILL.md | GitHub Skill | 全文讀完（3,380字元） | 強調三視圖只鎖定當下單一視覺風格，換風格拍片必須重做該風格專用三視圖。 | 寫死「一風格一三視圖」硬規則 |
| 04 | https://github.com/xiongxianzhu/xskills/blob/main/skills/ai-drama/character-turnaround-sheet/SKILL.md | GitHub Skill | 全文讀完（2,021字元） | 通用角色三視圖提示詞模板，明確正側背比例對齊與純色無干擾背景。 | 雙排四視角＋純中性灰 #808080 無縫背景 |
| 05 | https://github.com/Square-Zero-Labs/video-prompting-skill/blob/main/video-prompting/references/workflows/character-sheets.md | GitHub Skill | 全文讀完（10,545字元） | 先產角色資產表再拿資產表當參考圖生場景首幀，大幅壓低跨鏡變臉率。 | 確立 04 資產表直接交棒 05 分鏡首幀圖 |
| 06 | https://docs.midjourney.com/hc/en-us/articles/36285124473997-Omni-Reference | 官方文件 | 全文讀完（5,716字元） | Midjourney Omni Reference 官方說明如何將角色或道具跨鏡精準置入新場景（註：付費工具，僅參考方法不購買）。 | 借鑑「主體參考圖＋場景光分離」概念 |
| 07 | https://docs.midjourney.com/docs/style-reference | 官方文件 | 全文讀完（6,836字元） | Style Reference 將「視覺風格」與「角色造型」拆開控制，避免風格漂移。 | 模板增設獨立【風格】槽位（從 15 填入） |
| 08 | https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version | 官方文件 | 全文讀完（6,464字元） | 說明畫幅比例上限與多格資產表適合採 16:9 寬幅橫圖呈現。 | 三視圖預設採 16:9 寬幅雙排構圖 |
| 09 | https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model | 官方文件 | 全文讀完（5,577字元） | 支援最多 4 張參考圖同時組合（臉、衣、場景、風格分離），提升複雜鏡頭一致性。 | 支援「臉圖＋衣圖分離」多參考圖交棒步驟 05 |
| 10 | https://docs.bfl.ml/guides/usecases_editing_character_consistency | 官方文件 | 全文讀完（2,284字元） | Black Forest Labs 官方指南：以 FLUX 參考圖維持角色跨鏡身份與服裝一致。 | 免費端點推薦列明 FLUX / Nano Banana Pro |
| 11 | https://docs.bfl.ml/kontext/kontext_image_editing | 官方文件 | 全文讀完（7,737字元） | 提示詞應明確指出「保留哪裡、只修改哪裡」，防止改角度時連臉一起改掉。 | 參考圖交棒必寫明「對照什麼、忽略什麼」 |
| 12 | https://docs.bfl.ml/guides/prompting_summary | 官方文件 | 全文讀完（1,734字元） | FLUX 官方提示詞總覽：以精確自然語言描述結構、材質、光線與背景，勝過雜亂標籤堆砌。 | 主模板採完整英文自然句＋具體數值 |
| 13 | https://docs.bfl.ml/kontext/kontext_text_to_image | 官方文件 | 全文讀完（8,222字元） | 文生圖固定角色身份需鎖定年齡、髮型、衣料與配飾細節，避免模糊詞。 | 寫死年齡、頭身比、五官與衣料 Hex |
| 14 | https://docs.bfl.ml/guides/prompting_editing_multi_reference | 官方文件 | 全文讀完（7,265字元） | 多圖參考編輯示範把圖 A 角色放進圖 B 場景，前提是原角色圖背景乾淨且無劇烈色偏。 | 強制 5600K 中性棚拍平光（光比 1.2:1） |
| 15 | https://islandclass.org/2026/09/26/character-turnarounds-model-sheets/ | 專業動畫資料 | 全文讀完（5,658字元） | 動畫模型表標準視角（正／側／背／3/4）須以水平輔助線對齊頭頂、眼、肩、腰、膝、腳底。 | 6 條水平輔助線對齊誤差 ≤1% 列為硬檢核 |
| 16 | https://www.dreampixelforge.com/blog/character-turnaround | 專業動畫資料 | 全文讀完（10,669字元） | 正交無透視畸變（Orthographic）＋對稱自然站姿（A-pose）才能讓各角度一致。 | 鎖定正交視角＋自然 A-pose（每手精確 5 指） |
| 17 | https://turnaroundgen.com/character-reference-sheet | 專業工具文件 | 全文讀完（15,628字元） | 標準角色參考表結構包含全身多視角＋表情特寫格，但切忌在圖面印文字防亂碼。 | 畫面零文字死命令（禁印 Front/Side/Name 字樣） |
| 18 | https://www.multiangle.ai/blog/character-turnaround-sheet-from-one-image | 專業教學文章 | 全文讀完（13,104字元） | 從單張定妝照推展成多視角三視圖的 3 種方法，避免直接一次生錯臉。 | 不合格返工支援「先鎖正面臉→再展四視角」 |
| 19 | https://www.mimiccartoon.com/post/character-turnaround-sheet-3d-cartoon-model-guide | 專業 3D 資料 | 全文讀完（14,824字元） | 3D 卡通三視圖關鍵在頭身比（4.5–5.5 頭身）、清晰剪影與布料厚薄體積感。 | 3D 變體寫死 4.5–5.5 頭身＋體積材質細節 |
| 20 | https://animeartmagazine.com/head-to-body-ratio-this-simple-anime-illustration-technique-will-give-you-perfect-proportions-every-time/ | 專業動漫資料 | 全文讀完（5,230字元） | 日漫「頭身（Toushin）」比例標準：少年少女 6–7 頭身、成人 7–7.5 頭身、Q 版 2–3 頭身。 | 2D 動漫變體寫死明確頭身比＋平塗塞璐璐邊線 |
| 21 | https://alcoholconcern.org.uk/anime-character-reference-sheet.html | 專業動漫資料 | 打不開（連線失敗） | 無法存取該網址，未計入 50 份有效來源。 | 未使用 |
| 22 | https://www.meshy.ai/3d-tools/character-turnaround-generator | 專業 3D 資料 | 全文讀完（6,372字元） | 3D 角色表需在 A-pose 下讓手臂與軀幹留出間隙（約 30–45°），避免衣物與手肘沾黏。 | 寫死雙手微離身 A-pose 30–45° |
| 23 | https://www.clipstudio.net/how-to-draw/archives/164740 | 專業動畫資料 | 全文讀完（8,089字元） | Clip Studio 官方模型表教學：除全身轉面外，必附頭部多角度與 3 種核心表情格。 | 下排鎖定 3 格臉部表情特寫（平靜／微側／側臉） |
| 24 | https://animeartmagazine.com/using-head-to-body-ratio-to-adjust-a-characters-height-and-age-part-1/ | 專業動漫資料 | 全文讀完（3,825字元） | 用頭身比精準區分角色年齡與身高差，多角色同框時才不會忽高忽矮。 | 多角色清單必註明彼此身高比例差 |
| 25 | https://toziagency.com/blog/character-turnaround-sheet/ | 專業 3D 資料 | 全文讀完（4,217字元） | 區分三視圖（鎖幾何比例）與設定集（鎖表情道具），兩者合於雙排表最實用。 | 採用上排四視角＋下排三臉特寫雙排制 |
| 26 | https://www.3daistudio.com/templates/character-turnaround-sheet | 專業 3D 資料 | 全文讀完（8,391字元） | 正、側、背三視圖必須保持衣擺、扣子、口袋與配飾高度完全對齊。 | 檢查清單納入左右對稱與配飾高度核對 |
| 27 | https://www.creatuneagency.com/en/blog/character-turnaround-model-sheet/ | 專業 3D 資料 | 全文讀完（3,603字元） | 給 3D 師的模型表必須去陰影、去環境反射、色塊清楚，避免把場景光烤死。 | 強制無地面陰影、無牆面陰影、純灰背景 |
| 28 | https://consistentcharacterai.com/character-turnaround | 提示詞庫 | 全文讀完（12,969字元） | 多角度轉面提示詞必須鎖定單一髮型分線與唯一主色盤，不讓側背面自己發明新裝飾。 | 負面提示詞禁背面多出未定義配飾 |
| 29 | https://tellprompt.com/guides/consistent-ai-character-prompts | 提示詞庫 | 打不開（頁面空白／需前端渲染） | 無法取得正文內容，未計入 50 份有效來源。 | 未使用 |
| 30 | https://www.sprites.ai/blog/character-reference-sheet | 提示詞庫 | 全文讀完（7,842字元） | 角色參考表提示詞要寫清視角排列順序（由左到右：正→左→右→背），避免視角重複。 | 寫死由左到右 0°／90°左／90°右／180° 排列 |
| 31 | https://diyai.io/ai-tools/image-generation/ai-character-sheet/ | 專業教學文章 | 全文讀完（13,314字元） | 同一角色若換裝，拆出獨立服裝平鋪圖比整張重畫更穩。 | 納入「臉衣分離法」 |
| 32 | https://anytoprompt.net/blog/consistent-characters-ai-images | 專業教學文章 | 全文讀完（8,111字元） | 把角色外觀寫成一段固定不改的「角色身分句」，全片每鏡原封不動貼上。 | 強制輸出 1 段可逐字複製的英文錨點句 |
| 33 | https://aistheticos.ai/blog/multiple-consistent-ai-characters-in-one-scene/ | 專業教學文章 | 全文讀完（8,583字元） | 多角色同框容易互相串臉，先各自建立獨立三視圖並給迥異剪影與主色盤。 | 多角色必分開建表且主色 Hex 明顯拉開 |
| 34 | https://charafold.com/character-reference-sheet-template/ | 專業設計資料 | 全文讀完（6,534字元） | 先把單張角色圖與各視角生成過關，再檢核對齊，不強求一次生完所有道具。 | 角色、場景、關鍵道具分表製作 |
| 35 | https://neural.love/ai-art-generator/1f1de756-7d14-6b16-ba05-5bd5cf8b830e/character-reference-sheet-strict-minimalist-stickman-style-flat-2d-uniform-thick-outline-no-shading-no-gradients-no-realistic-anatomy-indonesian-young-man-tegar-perfectly-round-plain-white-head-with-only-two-round-eyes-with-small-pupils-two-thick-expressive-eyebrows-one-simple-curved-line-for-the-mouth-sweat-drop-for-panic-no-nose-no-ears-no-other-facial-details-one-solid-smooth-side-swoosh-black-hair-shape-on-top-of-the-head-not-spiky-small-simple-torso-arms-and-legs-drawn-as-thick-lines-with-rounded-ends-hands-as-simple-round-mitten-shapes-without-fingers-clothing-as-flat-colour-shapes-without-folds-light-blue-short-sleeve-shirt-dark-trousers-cream-sneakers-a-single-teal-lanyard-line-with-a-small-square-id-card-around-the-neck-and-a-small-backpack-maximum-5-flat-colours-no-glasses-no-cap-no-beanie-no-yellow-no-green-no-checkered-pattern-views-front-three-quarter-side-plus-6-expressions-curious-worried-shocked-relieved-confident-exhausted-plain-light-background-pure-stickman-without-nose-or-ears-hands-without-fingers-smooth-hair-tuft-teal-lanyard | 提示詞實例 | 全文讀完（5,656字元） | 極簡火柴人角色表神級示範：等粗黑外框、無陰影無漸層、無鼻無耳、圓形手套手、最多 5 個純色塊＋1 個辨識配件。 | 火柴人簡筆變體鎖定「≤5 色塊＋等粗線條＋無鼻無耳＋1 辨識配件」 |
| 36 | https://www.youtube.com/watch?v=VuMZMkWgnGE | 專業教學影片 | 全文讀完（6,233字元，含字幕） | 畫多角色時用固定頭高單位鎖死彼此身高比例，避免同場人物忽大忽小。 | 多角色清單寫死相對頭高比例 |
| 37 | https://pixeli.pebbly.space/knowledge/rules/36-character-design | 專業設計資料 | 全文讀完（23,483字元） | 簡化角色全靠「剪影辨識度＋色彩分區」，細節越少越要把特徵濃縮到 1–2 個標誌物件。 | 簡筆／火柴人變體強調剪影＋標誌物件鎖定 |
| 38 | https://www.thedrawingwebsite.com/2012/10/10/stick-figures-with-style-basic-design/ | 專業繪畫資料 | 全文讀完（45,232字元） | 火柴人要好看不能亂畫，需控制頭身比、關節折點與肢體平衡，靠姿勢傳達情緒。 | 火柴人變體規定頭身比（3–4 頭高）與粗細統一外框 |
| 39 | https://docs.google.com/document/d/1VtapNnxoNh42WTOhMQ3DHiGdiKIeOigVXMUopALxtzY/edit?usp=sharing | 電影提示詞包（沿用#02） | 全文讀完（20,049字元） | 建立固定角色表後才進逐鏡電影提示詞，全片視覺不漂移。 | 角色表前置於首幀與生影 |
| 40 | https://drive.google.com/file/d/1QhF3vChcynEiW6RXd4AiSsbCHLltiNlE/view | 3D動畫PDF（沿用#03） | 全文讀完（11,210字元） | 角色固定描述一字不改複製到每鏡，跨鏡維持零變臉。 | 輸出逐字鎖定英文錨點句 |
| 41 | https://drive.google.com/file/d/1EPAkYKzliUHC1aSgfF4QPsH2asxgwBff/view | 3D動畫PDF（沿用#04） | 全文讀完（11,101字元） | 示範 Portrait→Create Body→Scene Images 漸進鎖角法。 | 局部返工採用先臉後身漸進法 |
| 42 | https://stopslopstudio.com/free-tools/movie-skill/ | 電影導演技能（沿用#07） | 全文讀完（5,386字元） | 交給下一步參考圖時，必明寫「每張參考圖對照什麼、要忽略什麼」。 | 輸出欄強制附「參考圖使用與忽略說明」 |
| 43 | https://drive.google.com/file/d/1OC1uBzX33qsMwsG1KZ4etziqsEtIaG6Y/view | 實戰素材包（沿用#10） | 全文讀完（2,275字元） | 拆開臉圖＋衣圖兩張獨立資產，換裝不換臉。 | 換裝角色必拆臉圖＋衣圖兩張 |
| 44 | https://www.youtube.com/watch?v=fdDmrlzwqFg | 教學影片（沿用#13） | 全文讀完（3,890字元） | 免費長片流水線第一步即建立角色道具資產表。 | 同步覆蓋角色、場景與關鍵道具三視圖 |
| 45 | https://www.youtube.com/watch?v=xgSNTJllotU | 教學影片（沿用#15） | 全文讀完（5,844字元） | 角色全名鎖定且一律設為成年人角色，避免平台安全過濾誤判。 | 角色設定寫死具體成年年齡區間 |
| 46 | https://www.youtube.com/watch?v=IlSsk4KPgT8 | 教學影片（沿用#17） | 全文讀完（4,364字元） | 雙圖參考分工：圖 1 鎖角色、圖 2 鎖風格；低解析測過再超分。 | 支援角色圖＋風格槽位分工 |
| 47 | https://www.youtube.com/watch?v=qz9QF2PRqVw | 教學影片（沿用#21） | 全文讀完（1,338字元） | 角色、服裝、空間描述逐段原封不動複製。 | 場景三視圖（正／側／鳥瞰）同享固定空間錨點 |
| 48 | https://www.youtube.com/watch?v=2gLuYALFbJI | 教學影片（沿用#26） | 全文讀完（2,623字元） | 精密道具採正／側／頂三視圖核對幾何誤差。 | 關鍵道具套用正／側／頂三視圖 |
| 49 | https://www.youtube.com/watch?v=cVoI28k46Xc | 教學影片（沿用#27） | 全文讀完（3,925字元） | 寫實人物鎖定精確年齡區間（如 22–26 歲）、臉型與自然微表情，圖轉影不變形。 | 真人寫實變體寫死精確年齡與皮膚微紋理 |
| 50 | https://www.youtube.com/watch?v=JHKRbk-_ebQ | 教學影片（沿用#29） | 全文讀完（5,554字元） | 多角度角色參考表核對臉骨與服裝一致，並同步綁定聲線設定。 | 角色表附註聲線標籤對齊步驟 07 配音 |
| 51 | https://www.youtube.com/watch?v=GsxvFk4FwXY | 教學影片（沿用#30） | 全文讀完（5,287字元） | 資產表採多版本抽卡篩選淘汰，絕不拿變形圖硬做後續。 | 檢查清單未達標直接重抽該表 |
| 52 | https://www.youtube.com/watch?v=W-1mc9pHAHM | 教學影片（沿用#31） | 全文讀完（2,534字元） | 臉部特寫分部位寫清眼神、眉型與唇線，特寫不崩壞。 | 下排三格臉部特寫寫死五官細節 |
| 53 | https://www.youtube.com/watch?v=qgtfB3P2bbw | 教學影片（沿用#33） | 全文讀完（6,029字元） | 單一固定角色卡＋服裝錨點跨多場景穩定出片。 | 角色錨點句跨場景零修改沿用 |
| 54 | https://www.youtube.com/watch?v=0R9VbpM1plk | 教學影片（沿用#49） | 全文讀完（6,743字元） | 雙排角色資產表黃金版型：上排四全身視角＋下排三表情特寫，純灰無陰影。 | 直接採用雙排黃金版型為主模板 |
| 55 | https://www.youtube.com/watch?v=OR56-kmegNc | 教學影片（沿用#50） | 全文讀完（4,655字元） | 35mm/50mm 寫實人物三欄表，嚴格鎖定臉骨、五官間距、髮際線與布料材質。 | 真人寫實變體鎖定 50mm 無畸變鏡頭與臉骨細節 |
