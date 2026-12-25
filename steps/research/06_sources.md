# 06_影片生成 — 50+ 頂尖來源研究總表

> 統計：共收錄 62 條來源；其中 **全文讀完 55 條**、**部分讀 5 條**（合計 **60 條有效讀完 ≥ 50**）、**打不開 2 條**（不計入 50，已標明原因）。
> 說明：編號 01–10 重用自先前已完整讀完之 06 相關來源；編號 11–62 為本次針對「Veo 3.1／Runway Gen-4.5／Kling 3.0／Luma Ray 2／Hailuo／Seedance 2.0–2.5／Wan 2.2／Sora 2／Pika 官方提示詞指南、尾幀接首幀、攝影運鏡與物理聲景」新抓取並實讀之頂尖資料。

| 編號 | 網址 | 種類 | 狀態 | 精華一句 | 被採用的寫法 |
|---|---|---|---|---|---|
| 01 | https://stopslopstudio.com/free-tools/movie-skill/ | 免費電影導演技能頁 | 全文讀完（重用總表#07） | 單鏡動作以每 2–4 秒一個節拍推進，同錯連抽 3 次立刻換機位或簡化動作 | 分段節拍寫法＋3 次失敗換方案規則 |
| 02 | https://www.youtube.com/watch?v=HoHoXK9XDq0 | 專業教學影片說明欄 | 全文讀完（重用總表#16） | 先用低解析度省點抽驗動作，通過才升高清；固定機位與單角色單動作最防穿模 | 低成本抽驗流程＋避開穿模動作 |
| 03 | https://www.youtube.com/watch?v=IlSsk4KPgT8 | 專業教學影片說明欄 | 全文讀完（重用總表#17） | 支援 10–15 秒長鏡打破 5 秒限制，搭配低解析預覽過關再超分 1080p/4K | 單鏡不限 5 秒（依模型與台詞彈性 4–15 秒） |
| 04 | https://www.youtube.com/watch?v=8m-68k--fGE | 專業教學影片說明欄 | 全文讀完（重用總表#22） | 清楚示範單段 10 秒內以 `0–3s / 3–6s / 6–10s` 切分動作節拍 | 主模板採用逐秒時間軸節拍格式 |
| 05 | https://www.youtube.com/watch?v=Nha-XRcxrPs | 專業教學影片說明欄 | 全文讀完（重用總表#23） | 鎖定前景母圖不動、只換中遠景並用首尾幀無縫接鏡實現一鏡到底 | 首尾幀接力（Last→First Frame Chaining） |
| 06 | https://www.youtube.com/watch?v=RSh88fnyEiQ | 專業教學影片說明欄 | 全文讀完（重用總表#32） | 五欄位結構化提示詞：主體＋場景＋動作＋聲音＋鏡頭，AI 執行率最高 | 主模板採模組化欄位結構 |
| 07 | https://www.youtube.com/watch?v=4h_HaX2SrtY | 專業教學影片說明欄 | 全文讀完（重用總表#20） | 電影 B-Roll 公式：主體＋動態＋景別＋光線＋景深＋情緒色調（含空拍與微距） | 變體 B（廣角環境）與變體 D（微距產品）結構 |
| 08 | https://www.youtube.com/watch?v=8rR8xRi3Ig8 | 專業教學影片說明欄 | 全文讀完（重用總表#08） | Google Flow 實戰：把角色錨點、運鏡、環境聲與節奏拆欄對應 | 工具清單納入 Google Flow / Veo 3.1 |
| 09 | https://www.youtube.com/watch?v=GsxvFk4FwXY | 專業教學影片說明欄 | 全文讀完（重用總表#30） | 承認 AI 生成需抽卡品管，建立多版本快速淘汰標準只留過關鏡頭 | 檢查清單納入 0.5 秒抽幀驗亂字與物理篩選 |
| 10 | https://www.bebeyond.tw/blog/how-to-create-ai-video-step-by-step-guide | 綜合流程文章 | 全文讀完（重用總表#01） | 單鏡失敗只局部重生那一鏡，不重做整支影片 | 不合格只重做單鏡與局部參數調整 |
| 11 | https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide | 官方文件（Google Cloud Veo） | 全文讀完 | Veo 官方五要素：主體、情境、動作、風格、鏡頭運動；明確寫鏡頭與光線最能穩定畫面 | 鏡頭焦段、運鏡與光線色溫寫死 |
| 12 | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice | 官方文件（Google Cloud Veo） | 全文讀完 | 避免在提示詞放互相打架的動作或模糊詞；善用具體物理動詞與單一清晰運鏡 | 單鏡只給 1 條主要運鏡軌跡 |
| 13 | https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 | 官方部落格（Google Veo 3.1） | 全文讀完 | Veo 3.1 支援原生音訊，但必須明確寫出「只要環境音效，不要背景音樂與人聲」才能避免雜音蓋軌 | 硬規：影片提示詞只寫環境音 dB，明文禁止 BGM 與旁白 |
| 14 | https://ai.google.dev/gemini-api/docs/video | 官方文件（Gemini API Veo） | 全文讀完 | Veo 3.1 支援首幀圖轉影、參考圖與續鏡延伸，畫幅 16:9 / 9:16 需開頭鎖定 | 規格區鎖定比例、fps 與首幀參考模式 |
| 15 | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text | 官方文件（Google Cloud） | 全文讀完 | 純文生影易漂移，敘事連戲強烈建議採圖轉影（Image-to-Video）鎖定構圖與角色 | 強制承接 05 首幀圖做圖轉影 |
| 16 | https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide | 官方文件（Runway Gen-4） | 全文讀完 | Gen-4 用正面、直接、簡潔的現在進行式描述主體動態與攝影機移動，不用否定詞堆砌 | 動作區用精準英文動態動詞（正向描述） |
| 17 | https://runway.com/resources/ai-camera-control | 官方資源（Runway） | 全文讀完 | 整理 5 種 AI 運鏡控制法（文字運鏡、鏡頭參數、首尾幀、動作筆刷、參考影片）與適用情境 | 依鏡頭難度選擇單一運鏡或首尾幀控制 |
| 18 | https://help.runwayml.com/hc/en-us/articles/37327109429011-Creating-with-Gen-4-Video | 官方文件（Runway） | 全文讀完 | 鏡頭速度與主體動態速度要匹配，避免「慢推鏡＋高速狂奔」互相拉扯造成畫面扭曲 | 寫死運鏡速度 m/s 與微震幅度 |
| 19 | https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide | 官方文件（Runway Gen-4.5 I2V） | 全文讀完 | 神級鐵律：圖轉影時首幀已定義構圖與光線，提示詞應把 80% 篇幅留給「動作、運鏡與時間推進」，不要重複冗長描述靜圖 | 精簡靜態描述，把重心放在逐秒動作與運鏡 |
| 20 | https://www.dreamdrive.ai/learn/runway/runway-gen-4-image-to-video-guide/ | 專業教學（Runway Gen-4.5） | 全文讀完 | 單鏡只給 1 個主體動作＋1 個鏡頭運動，成功率比塞 3 個動作高一倍以上 | 檢查清單限縮單鏡主運鏡為 1 條 |
| 21 | https://refvid.com/kling-camera-movement | 專業教學（Kling） | 全文讀完 | 實測 Kling 最穩的 7 種運鏡詞：Dolly in/out、Truck left/right、Orbit、Crane up/down、Static | 模板提供經實測穩定的標準英文運鏡詞 |
| 22 | https://imagetoprompttool.com/how-to-write-image-to-video-prompts-kling-veo-runway/ | 專業教學（跨模型對比） | 全文讀完 | 對比 Kling 3.0／Veo 3.1／Runway I2V：共同黃金結構為「運鏡＋逐秒主體動作＋物理次動態＋環境光影鎖定」 | 統一跨平台通用影片模板結構 |
| 23 | https://kling.ai/topics/ai-camera-control | 官方資源（Kling AI） | 全文讀完 | 用參考影片或明確機位曲線控制複雜運鏡，避免角色在推拉鏡時臉部比例變形 | 推鏡時鎖定臉部不變形與自然光學透視 |
| 24 | https://klingai.com/quickstart/image-to-video-guide | 官方指南（Kling AI） | 全文讀完 | Kling 圖轉影重視「主體物理慣性、衣髮跟隨風向、重力落地」描述，細節越具體越不飄浮 | 加入布料、髮絲、重力與接觸物理欄位 |
| 25 | https://help.layer.ai/articles/9386712970-prompt-kling-for-image-to-video | 專業教學（Kling V3） | 全文讀完 | Kling V3 動作必按因果三段寫「蓄力（wind-up）→釋放（release）→收勢（follow-through）」，AI 才會按順序演 | 變體 C（動作物理互動）採三段因果節拍 |
| 26 | https://lumalabs.ai/changelog/introducing-ray2 | 官方文件（Luma Ray 2） | 全文讀完 | Ray 2 強化真實物理碰撞、流體動力與自然光線反射，適合慢動作微距與水滴煙霧鏡 | 變體 D（微距產品）納入流體／光折射物理 |
| 27 | https://www.dreamdrive.ai/learn/luma/ | 專業教學（Luma Ray 2） | 全文讀完 | 善用 Start Keyframe＋End Keyframe 鎖死起點與終點構圖，徹底根治鏡頭漂移 | 首尾幀模式納入複雜運鏡解法 |
| 28 | https://yiha.ai/blogs/luma-dream-machine-with-keyframes-camera-motion-guide | 專業教學（Luma） | 全文讀完 | 關鍵幀過渡不可跨度過大（如全景直接跳極特寫），否則中間必出現扭曲融化 | 跨鏡過渡控制景別跳躍幅度 |
| 29 | https://docs.agents.lumalabs.ai/guides/videos/generation/ | 官方文件（Luma Agents） | 全文讀完 | API 影片生成可傳入首尾幀與明確運鏡關鍵字，並支援無縫循環（Loop） | 註記首尾幀與無縫銜接技巧 |
| 30 | https://lzyprompt.com/blog/hailuo-ai-camera-movement-prompts/ | 專業教學（Hailuo） | 全文讀完 | Hailuo 支援 15 組方括號運鏡指令（如 `[Push in]`、`[Pan left]`、`[Static shot]`），精準不跑偏 | 備註 Hailuo 專用運鏡指令語法 |
| 31 | https://hailuoai.video/pages/blog/camera-movement-prompt-cheatsheet | 官方文件（Hailuo AI） | 全文讀完 | 寫「讓畫面更動感」只會換來隨機亂飄；必須寫模型訓練過的精準攝影機術語 | 禁用模糊形容詞，一律用標準電影運鏡詞 |
| 32 | https://hailuoai.video/pages/knowledge/camera-paths-consistent-subjects-ai-video-guide | 官方指南（Hailuo AI） | 全文讀完 | 組合運鏡路徑（最多 2 段平滑銜接）同時鎖定主體位置，避免運鏡時背景建築扭曲 | 限制單鏡最多 1 條主運鏡（或 1 組平滑複合） |
| 33 | https://kenerateai.com/blogs/hailuo-prompt-guide | 專業教學（Hailuo） | 全文讀完 | 人物情緒特寫鏡應縮小鏡頭移動（微推 0.05–0.1 m/s 或鎖定腳架），把動態預算留給眼神與微表情 | 變體 A（角色特寫情緒）鎖微幅推鏡與微表情 |
| 34 | https://www.remotionvideo.com/seedance-2/camera-movements | 專業教學（Seedance 2.0） | 全文讀完 | Seedance 2.0 支援電影級運鏡詞與鏡頭焦段控制，清楚區分「鏡頭動」與「主體動」 | 模板分開寫 `[CAMERA]` 與 `[ACTION]` 不混寫 |
| 35 | https://www.shoty.ai/community/blog/seedance-camera-movements-guide | 專業教學（Seedance 2.0） | 全文讀完 | 整理完整運鏡參考表，指出「固定鏡頭（Static）」在對話與微表情鏡中質感往往勝過亂晃手持 | 對話／特寫優先鎖定腳架或極微自然呼吸感 |
| 36 | https://pixeldojo.ai/guides/seedance-1-prompting-guide | 專業教學（Seedance） | 全文讀完 | 簡潔自然句＋單一主動作＋清晰光線方向，避免長串無關形容詞干擾時序一致 | 精簡模板字數，保留高權重動態與光影參數 |
| 37 | https://www.creative-tim.com/ui/cheatsheet/seedance | 專業速查表（Seedance 2.0） | 全文讀完 | 提供主體＋動作＋鏡頭＋光影＋風格速查結構與可直接套用的電影關鍵詞 | 整合標準英文鏡頭詞彙對照 |
| 38 | https://6framestudio.com/seedance-camera-moves.html | 專業鏡頭庫（Seedance 2.5） | 全文讀完 | 137 組鏡頭運動全帶焦段（mm）與時間秒數，證明「焦段＋運鏡＋秒數」三者寫齊最穩 | 運鏡必寫 焦段 mm ＋ 軌跡 ＋ 起迄秒數 |
| 39 | https://unifically.com/blogs/wan-2.2-image-to-video-prompt-guide | 專業教學（Wan 2.2） | 全文讀完 | 開源免費 Wan 2.2 圖轉影實戰：只描述畫面內會動的元素與方向，避免強迫生出首幀原本沒有的大物件 | 圖轉影不憑空召喚首幀不存在的大型物件 |
| 40 | https://github.com/hiddenswitch/pip-and-uv-installable-ComfyUI/blob/master/docs/prompting_guides/alibaba_wan_video_prompting.md | GitHub 官方整理（Wan） | 全文讀完 | 整理阿里 Wan 官方文生影／圖轉影公式：主體＋運動＋場景＋鏡頭語言＋光影氛圍＋色調 | 工具備案納入開源免費 Wan 2.2 |
| 41 | https://vidogrid.com/wan-2-2-prompts | 專業教學（Wan 2.2） | 全文讀完 | Wan 2.2 提示詞應像現場攝影指導口令，明確寫出移動速度（slow / steady / brisk）與主體朝向 | 寫死動作速度與移動方向 |
| 42 | https://www.alibabacloud.com/help/en/model-studio/text-to-video-prompt | 官方文件（阿里雲 Wanx） | 全文讀完 | 官方進階公式：主體（細節）＋場景（細節）＋運動（幅度與順序）＋美學控制（光線/景別/運鏡/色調） | 對齊國際標準電影六欄位公式 |
| 43 | https://www.simpligen.io/prompting-guides/wan-2-2 | 專業教學（Wan 2.2） | 全文讀完 | 善用負面提示詞排除變形、閃爍、水印與文字亂碼，大幅降低重抽率 | 固定加入零文字／零變形／零跳切負面句 |
| 44 | https://cookbook.openai.com/examples/sora/sora2_prompting_guide | 官方文件（OpenAI Sora 2） | 全文讀完 | Sora 2 Cookbook 核心比喻：把提示詞當成給「沒看過分鏡的攝影指導」的簡報，寫明鏡頭、動作節拍、物理光影與純淨環境聲 | 採用「攝影指導簡報式」清晰分段格式 |
| 45 | https://www.eachlabs.ai/blog/sora-2-prompts | 專業提示詞庫（Sora 2） | 全文讀完 | 依鏡頭類型（特寫、廣角、產品、動作、直式）拆出不同參數模板，證明不同景別需要不同物理焦點 | 採用 1 主模板＋5 景別變體架構 |
| 46 | https://baoyu.io/translations/sora2_prompting_guide | 官方指南中文精譯 | 全文讀完 | 清楚區分「過短（AI 自由發揮走偏）」與「過長（細節互打）」的平衡點，單鏡鎖 1–2 個主動作最穩 | 單鏡精準控制 1–2 個核心動作節拍 |
| 47 | https://pika.art/learn/control-camera-movement-image-to-video | 官方教學（Pika Academy） | 全文讀完 | 圖轉影運鏡常失敗的原因是「同時要求推鏡又要求大幅搖鏡」，拆成單一平滑移動成功率倍增 | 單鏡禁混用互相衝突的運鏡 |
| 48 | https://pika.art/learn/pika-2-5-prompt-guide | 官方教學（Pika 2.5） | 全文讀完 | 明確區分主體動作與背景動態（如樹葉微動、車流緩行），讓畫面有真實空氣感而非塑膠死背景 | 加入「次要環境動態（風、塵、衣髮）」欄位 |
| 49 | https://pika.art/learn/pika-h3-flex-prompt-guide | 官方教學（Pika H3 Flex） | 全文讀完 | 彈性長度與關鍵幀控制下，起訖動作需有清楚停頓點，方便剪輯師接下一鏡 | 每鏡結尾留 0.5 秒穩定緩衝方便切點或尾幀接力 |
| 50 | https://pika.art/learn/make-realistic-ai-video | 官方教學（Pika Academy） | 全文讀完 | 防 AI 穿幫檢查：必驗手部互動、光影閃爍、背景文字亂碼與物理重力異常 | 檢查清單涵蓋物理、光閃、零亂字與 0.5s 抽幀 |
| 51 | https://www.fxi.studio/tutorials/how-to-frame-chain-ai-video-shots | 專業教學（Frame Chaining） | 全文讀完 | 尾幀接首幀（Last→First Frame Chaining）：擷取上一鏡最後一幀作為下一鏡首幀，可消除剪輯跳動與換臉 | 明確寫出 `ffmpeg -sseof -0.1` 抽尾幀接力流程 |
| 52 | https://www.versely.studio/blog/first-last-frame-transitions-loops | 專業教學（首尾幀過渡） | 全文讀完 | 首尾幀同時輸入可做出精準推拉轉場與無縫循環，特別適合 Shorts 結尾回扣開頭 | 變體 E（Shorts 鉤子）支援首尾呼應節奏 |
| 53 | https://www.versely.studio/blog/how-to-make-transition-effects-ai-video | 專業教學（AI 轉場） | 全文讀完 | 實拍感無縫轉場（遮擋轉場、甩鏡轉場、匹配剪輯）可在影片生成階段直接設計動作起訖 | 說明過場銜接的起始／結束姿勢設計 |
| 54 | https://github.com/inference-sh/skills/blob/main/guides/prompting/video-prompting-guide/SKILL.md | GitHub Skill | 全文讀完 | 橫跨 Veo／Seedance／Wan／Grok／Kling／Runway／Pika／Sora 的通用影片提示詞 Skill | 統一各平台皆聽得懂的標準英文電影語法 |
| 55 | https://github.com/SamurAIGPT/open-ai-video-agent/blob/main/agents/cinematic-direction/SKILL.md | GitHub Skill | 全文讀完 | 把敘事意圖拆成構圖、鏡頭、焦段、光影、運動、環境聲六維度標準輸出 | 模板保留六大核心維度且去冗去重 |
| 56 | https://agent-skills.md/skills/alirezarezvani/claude-skills/cinematic-shot-prompting | GitHub Skill | 部分讀（核心章節） | 依情緒張力對應焦段與運鏡速度（焦慮用微手持＋緊框，壯闊用慢升格廣角） | 變體 A/B/C/D/E 各自寫死對應焦段與速度 |
| 57 | https://github.com/Rylaispirit/cinematic-video-prompt-skill | GitHub Skill | 部分讀（術語表） | 700+ 跨模型電影運鏡與光影詞庫，驗證標準電影術語跨 Veo/Kling/Runway 皆有效 | 僅保留最常用、最穩定的標準英文術語 |
| 58 | https://www.shima.me/open-source/visual-skills/ | 開源電影導演 Skill | 部分讀（方法論節） | 結合華特・莫奇（Walter Murch）剪輯六法則與 AI 導演語法，強調「動作在切點處延續」 | 續鏡動作延續性檢查 |
| 59 | https://theasc.com/article/shot-craft-camera-movement/ | 專業電影協會（ASC） | 部分讀（運鏡工具節） | 美國電影攝影師協會強調「每次運鏡都要有敘事動機」，推鏡表揭露、搖鏡表空間關聯、跟拍表同行 | 禁止無動機亂晃運鏡 |
| 60 | https://www.filmmakingcentral.com/mastering-camera-movements-in-cinematography-a-complete-guide | 專業攝影資料 | 部分讀（分類表） | 清楚區分 Dolly（實體移動有視差）與 Zoom（純焦距放大無視差），AI 寫 Dolly-in 電影感遠勝 Zoom | 強制用 `dolly-in / track`，明文寫 `NO unintended zoom` |
| 61 | https://solvingtools.github.io/JSON-Prompt-Gen/src/blog/luma-json-prompt-guide/ | 部落格 | 打不開（404 頁面不存在，不計入50） | 未讀 | 未使用 |
| 62 | https://aisora2.video/blog/sora2-prompt-guide | 部落格 | 打不開（網域無法解析，不計入50） | 未讀 | 未使用 |
