# 06B_圖片生成 — 50+ 頂尖來源研究總表

> 統計：共收錄 54 條來源；其中 **全文讀完 50 條**、**部分讀 4 條**（合計 **54 條有效讀完 ≥ 50**）、**打不開 0 條**。
> 說明：本表全部為本次針對「單張高階圖片生成（Midjourney／FLUX.2／Google Imagen & Nano Banana／Ideogram／Leonardo／SDXL & SD 3.5／GPT Image 1 官方指南、肖像打光、電影配色 Hex、微距皮膚材質與商業產品攝影）」新抓取並實讀之頂尖資料。

| 編號 | 網址 | 種類 | 狀態 | 精華一句 | 被採用的寫法 |
|---|---|---|---|---|---|
| 01 | https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List | 官方文件（Midjourney） | 全文讀完 | 完整參數清單（`--ar`、`--stylize`、`--chaos`、`--no`、`--sref`），明示長寬比與排除項須放在參數尾端 | 結構化畫幅與負面排除規則 |
| 02 | https://docs.midjourney.com/hc/en-us/articles/32023408776205-Prompt-Basics | 官方文件（Midjourney） | 全文讀完 | 精準名詞與具體光線詞遠勝長篇空洞形容詞；多餘詞反而稀釋主體權重 | 去廢話，保留具象物理與構圖詞 |
| 03 | https://docs.midjourney.com/hc/en-us/categories/32013335627533-Documentation | 官方索引（Midjourney） | 全文讀完 | 彙整版本差異、風格參考與進階參數入口 | 確認工具規格與版本機制 |
| 04 | https://shortcut-tools.com/en/prompts/midjourney/ | 提示詞速查庫 | 全文讀完 | 整理 46 組實用攝影與構圖指令對照，方便跨平台轉譯 | 鏡頭景別與構圖術語對照 |
| 05 | https://docs.bfl.ml/guides/prompting_unified_reference | 官方文件（Black Forest Labs） | 全文讀完 | FLUX 統一提示詞順序：主體→動作→風格→環境→光線→構圖，越靠前權重越高 | 主模板欄位嚴格按權重順序排列 |
| 06 | https://docs.bfl.ml/guides/prompting_unified_basics | 官方文件（Black Forest Labs） | 全文讀完 | FLUX 原生聽懂 6 碼 Hex 色碼（如 `#1F2E46`）與真實鏡頭焦段，無須靠堆砌「8k masterpiece」 | 主模板強制寫死主／輔／點綴三色 Hex |
| 07 | https://raw.githubusercontent.com/black-forest-labs/skills/master/skills/flux-image-best-practices/SKILL.md | GitHub Skill（BFL 官方） | 全文讀完 | 官方 FLUX 最佳實踐 Skill：涵蓋自然句結構、精準 Hex 鎖色、材質細節與多圖參考 | 直接採納 BFL 官方公式與 Hex 鎖色 |
| 08 | https://docs.bfl.ai/guides/prompting_summary | 官方文件（Black Forest Labs） | 全文讀完 | 速查表確認 FLUX.2 在自然語言敘述＋明確色溫／光圈下表現最穩 | 採用完整自然句＋明確光學數字 |
| 09 | https://deepmind.google/models/nano-banana/prompt-guide/ | 官方文件（Google DeepMind） | 全文讀完 | Nano Banana 官方強調像攝影師一樣描述構圖、視角、光線方向與材質，不用關鍵字亂湊 | 工具首推 Nano Banana（免費額度）＋攝影師敘事句 |
| 10 | https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana | 官方部落格（Google Cloud） | 全文讀完 | 詳解 Nano Banana 在寫實肖像、產品微距、資訊視覺與多參考鎖角的實戰提示詞結構 | 變體 A/C/D 結構借鑑官方示範 |
| 11 | https://www.aiposthub.com/nano-banana-trends-2026-google-14-prompts-20261215/ | 專業整理文章 | 全文讀完 | 拆解 Google 官方 14 種進階玩法（爆炸圖、透視剖面、設定表與品牌視覺） | 納入變體 D（概念／視覺隱喻構圖） |
| 12 | https://github.com/llegomark/google-imagen-3/blob/main/imagen_prompt_guide.md | GitHub 官方整理（Imagen） | 全文讀完 | Google Imagen 官方提示詞指南：主體＋背景＋風格＋攝影參數（焦段、快門、景深、光線） | 補齊攝影光學參數（焦段、光圈、景深） |
| 13 | https://docs.ideogram.ai/prompting/prompt-structure | 官方文件（Ideogram） | 全文讀完 | 穩定排序 `[圖像類型]+[主體]+[動作/位置]+[場景]+[光線]+[風格]`，出錯時能精準定位只改哪一段 | 對應「不合格只重做哪裡」的局部定位法 |
| 14 | https://docs.ideogram.ai/prompting/prompting | 官方文件（Ideogram） | 全文讀完 | 說明何時用字面寫實描述、何時用概念隱喻，並強調構圖留白利於後製排字 | 封面底圖與概念圖刻意留白 35–45% 給後製上字 |
| 15 | https://docs.ideogram.ai/prompting/vocabulary | 官方文件（Ideogram） | 全文讀完 | 官方詞彙表：整理鏡頭角度、年齡、體態、膚質與光線的精準英文詞 | 選用最高辨識度的標準英文光影與角度詞 |
| 16 | https://docs.ideogram.ai/prompting/json-prompting | 官方文件（Ideogram） | 全文讀完 | 結構化分欄可防止背景詞污染主體顏色（Color Bleeding） | 主體色與背景色分開標註 Hex 防止串色 |
| 17 | https://docs.ideogram.ai/create/models | 官方文件（Ideogram） | 全文讀完 | 說明模型在寫實與設計插畫的強項分野 | 風格槽位對接 `15_風格挑選庫.md` |
| 18 | https://www.dreamdrive.ai/learn/leonardo/ | 專業教學（Leonardo AI） | 全文讀完 | 涵蓋 Phoenix、Lucid Origin 與無損放大流程，適合免費每日點數補圖 | 列入免費備用生圖工具選項 |
| 19 | https://leonardo.ai/news/ai-image-prompts/ | 官方文章（Leonardo AI） | 全文讀完 | 強調用清晰的主視覺重心（Focal Point）與前中後景層次提升電影感 | 廣角場景變體強制寫明前／中／後三層景深 |
| 20 | https://docs.leonardo.ai/docs/phoenix | 官方文件（Leonardo Phoenix） | 全文讀完 | Phoenix 對長句指令服從度高，不需舊式括號加權語法 | 去掉舊式 `((word:1.4))` 權重語法，改自然英文 |
| 21 | https://blog.picassoia.com/leonardo-phoenix-1-0-prompts-settings-and-example-images | 專業教學（Leonardo） | 全文讀完 | 實測對比打光與材質詞對畫質的決定性影響 | 強化材質與光線比例參數 |
| 22 | https://www.altftool.com/imgprompt/guides/leonardo | 專業指南（Leonardo） | 全文讀完 | 整理免費額度高效生圖與低成本篩選流程 | 檢查清單強調單張先過關再超分 |
| 23 | https://www.whatshuang.com/posts/stable-diffusion-prompts | 專業教學（SDXL/SD 3.5） | 全文讀完 | 對比 SDXL 標籤式與 SD 3.5 自然句式差異，指出新世代模型全面偏向自然句 | 全套採跨模型通用自然句格式 |
| 24 | https://www.generative-ai-hacks.com/stable-diffusion-skin-gloss/ | 專業教學（寫實皮膚） | 全文讀完 | 精準控制皮膚微光澤、臉頰細絨毛與鼻樑反光，消除 AI 假蠟像感 | 變體 A（人物特寫）加入自然皮脂光與微毛孔 |
| 25 | https://learnprompt.org/stable-diffusion-prompts/ | 提示詞範例庫（SD 3.5） | 全文讀完 | 實測 14 組藝術與攝影構圖提示詞，驗證精準焦段與光向詞的效果 | 驗證焦段與光向詞跨模型有效 |
| 26 | https://freeaipromptmaker.com/blog/2026-05-17-master-sdxl-prompting-guide | 專業指南（SDXL） | 全文讀完 | 明確區分正向構圖要素與負面常見解剖雷區（多指、融手、斜眼） | 負面詞固定排除多指、塑膠臉、文字與浮水印 |
| 27 | https://www.mage.space/models/stable-diffusion-xl/prompting-guide | 專業指南（SDXL） | 全文讀完 | 說明負面詞不可過長，只列真正會發生的瑕疵最有效 | 負面詞精簡到 8–12 個高命中詞 |
| 28 | https://freeaipromptmaker.com/blog/2025-11-28-dall-e-3-photorealism-prompt-guide | 專業教學（GPT Image） | 全文讀完 | 更新至 GPT Image 寫實法則：避開「超寫實」空話，改寫鏡頭、底片顆粒與自然瑕疵 | 寫死 6–8% 自然顆粒與真實微小不對稱 |
| 29 | https://openai.com/academy/image-generation/ | 官方教學（OpenAI） | 全文讀完 | 官方教學強調「明確構圖座標、主體互動與分步迭代修改」 | 構圖明寫 X/Y% 座標與留白比例 |
| 30 | https://raw.githubusercontent.com/openai/skills/main/skills/.system/imagegen/references/prompting.md | GitHub Skill（OpenAI 官方） | 全文讀完 | 官方 imagegen Skill：定義嚴格結構、不變量約束（Invariants）與分步修改紀律 | 引入「不變量約束」與局部微調規則 |
| 31 | https://platform.openai.com/docs/guides/image-generation?image-generation-model=dall-e-3 | 官方文件（OpenAI API） | 全文讀完 | 說明畫幅規格與圖像生成最佳實務 | 鎖定 16:9 / 9:16 畫幅規格 |
| 32 | https://community.openai.com/t/dalle3-and-gpt-image-1-prompt-tips-and-tricks-thread/498040?page=6 | 官方開發者社群實戰 | 全文讀完 | 大量實測證明：想讓畫面乾淨零文字，絕不在提示詞裡提到「招牌／海報／標籤」，否則模型必生亂字 | 硬規：畫面零文字，票面／瓶身／招牌全空白或背向 |
| 33 | https://github.com/mikefluff/skills/blob/main/skills/image-prompt/SKILL.md | GitHub Skill | 全文讀完 | 模組化生圖提示詞 Skill，把風格與內容徹底解耦 | 風格統一抽離到 `15_風格挑選庫.md` 槽位 |
| 34 | https://github.com/olegspiridonovdev-spec/photoreal-image-skill | GitHub Skill（攝影級寫實） | 全文讀完 | 10 段攝影提示詞契約＋草稿→評審→定稿循環，教 AI 用攝影師思維取景，根治「一眼假 AI 感」 | 整合進主模板與檢查清單的攝影契約標準 |
| 35 | https://www.jxxy.net/ai/articles/A-GH-20261224-95551-photoreal-image-skill-prompt-contract/ | 中文深度拆解文章 | 全文讀完 | 深入解析 10 段攝影契約如何把光線色溫、微瑕、透視與布料垂墜寫成可驗證參數 | 檢核清單全面可量測化 |
| 36 | https://github.com/ahmedraza28/image-generation-skill/blob/main/skills/image-generation/SKILL.md | GitHub Skill | 全文讀完 | 標準化圖片生成流程與多平台參數適配 | 確保單一模板跨 Nano Banana / FLUX / Midjourney 通用 |
| 37 | https://github.com/jelle/claude-skills/blob/main/image-generation-realistic/SKILL.md | GitHub Skill | 全文讀完 | 專攻寫實人像與實拍質感，強調自然光比與真實環境反光 | 寫實變體納入環境反光與自然陰影衰減 |
| 38 | https://promptdeckai.com/portrait-lighting-setups-rembrandt-butterfly-split-rim/ | 專業攝影打光資料 | 全文讀完 | 九成「AI 圖看起來假」不是鏡頭錯，而是打光平掉；精準指定林布蘭／蝴蝶／側分割光與光比（2:1 至 8:1）即出大片 | 變體 A 寫死光型名稱與光比數值 |
| 39 | https://www.vividon.ai/articles/portrait-lighting-patterns | 專業攝影打光資料 | 全文讀完 | 詳解林布蘭、環形、蝴蝶、分割、貝殼與輪廓光六大經典肖像布光與適用情緒 | 填空提示提供情緒→經典光型速查 |
| 40 | https://www.versely.studio/blog/rembrandt-rim-and-butterfly-lighting-setups | 專業攝影教學 | 全文讀完 | 驗證 AI 模型精準聽懂 `Rembrandt lighting`、`rim light`、`butterfly lighting` 等專業光名 | 直接使用標準英文打光術語 |
| 41 | https://www.photoworkout.com/lighting-patterns/ | 專業攝影教學 | 全文讀完 | 說明主光高度、45° 側位與補光距離如何決定臉部立體度與陰影邊緣軟硬 | 鎖死主光角度、仰角與補光檔數 |
| 42 | https://yellowsquared.us/blog/posts/what-is-rembrandt-lighting-vs-loop-butterfly-and-split-lighting-in-portrait-photography | 專業攝影資料 | 全文讀完 | 明確區分四種人像布光的主光擺放鐘點位置，避免光向與陰影矛盾 | 要求眼神光鐘點與主光方向一致 |
| 43 | https://llamagen.ai/articles/cinematic-color-palette-guide | 電影色彩指南 | 全文讀完 | 電影級配色 60-30-10（或 55-30-15）主輔點綴黃金比例，避免畫面花成調色盤 | 主模板鎖定 主色 55%／輔色 30%／點綴色 15% Hex |
| 44 | https://framethrower.ai/movie-color-palettes | 電影色彩資料庫 | 全文讀完 | 分析 5,000+ 部電影色票，證實高質感畫面靠「冷暖色溫對比」與受控飽和度（40–75%） | 鎖定色溫冷暖對比與受控飽和度 |
| 45 | https://get-spark.io/blog/movie-colour-palettes | 電影色票解析 | 全文讀完 | 20 部經典電影 Hex 色票拆解，示範如何用 3 組 Hex 定死整支影片氛圍 | 與 `15_風格挑選庫.md` 色票欄位無縫銜接 |
| 46 | https://creativehut.org/library/colour-palettes-in-cinema/ | 電影攝影資料 | 全文讀完 | 互補色（青橘）、鄰近色、單色調各自對應不同敘事張力 | 變體 D（視覺隱喻）與變體 E（封面）善用強對比色 |
| 47 | https://wolfcrow.com/cinematic-color-palettes-a-complete-guide-for-beginners/ | 電影調色教學 | 全文讀完 | 強調先用「實際色溫光源」打出色彩對比，比事後亂套濾鏡自然十倍 | 主光／補光分別指定不同色溫 K（如 3200K vs 6500K） |
| 48 | https://aipromptgeneer.com/craft/micro-detail-prompts/ | 專業微距材質教學 | 全文讀完 | 黃金法則：「寫出具體細節，不要寫畫質空話」— 寫「鼻樑毛孔、飛散髮絲、起毛球羊毛、黃銅微刮痕」遠勝「ultra detailed 8K」 | 徹底刪除空泛畫質詞，改填 2–3 項具體微距材質 |
| 49 | https://queststudio.io/blog/make-it-look-real-prompt-rules | 專業寫實教學 | 全文讀完 | 拆解皮膚、雙手關節與光線反射三關，指出過度對稱的臉是 AI 假感最大元兇 | 明確加入自然微不對稱與手部關節細節 |
| 50 | https://www.creatifyai.in/blog/mastering-photorealistic-skin-texture-lighting-prompts | 專業人像教學 | 全文讀完 | 真實膚質必含次表面散射（Subsurface Scattering）於耳廓／鼻翼，才能呈現活人血色 | 變體 A 加入耳廓／指尖微透光（SSS） |
| 51 | https://lucaautomated.com/micro-expression-skin-realism-unretouched-freckles-catchlights-prompts/ | 專業人像微表情教學 | 部分讀（核心規則節） | 未修圖雀斑、真實虹膜紋理與自然眼神光可瞬間消除塑膠感 | 變體 A 寫明虹膜細節與眼神光鐘點 |
| 52 | https://www.sozee.ai/resources/ai-prompts-realistic-people-descriptions/ | 專業人物描述指南 | 部分讀（服裝與解剖節） | 具體描述布料織紋、縫線與垂墜重量，讓衣服像真的穿在身上而非貼圖 | 納入布料織紋與重力褶皺要求 |
| 53 | https://proshotmediagroup.com/blog/studio-lighting-for-product-photography/ | 商業產品攝影指南 | 部分讀（布光節） | 產品攝影靠柔光箱漸層高光（Gradient Highlight）勾勒瓶身與金屬邊緣，忌死白過曝 | 變體 C（商業產品微距）寫死柔光漸層反射與黑卡描邊 |
| 54 | https://51-8.com/blog/product-photography-lighting-guide | 商業攝影教學 | 部分讀（反光材質節） | 玻璃、金屬、霧面陶瓷各有對應光控法：玻璃用背光透射、金屬用大柔光板控高光條 | 變體 C 依材質區分高光與透射光寫法 |
