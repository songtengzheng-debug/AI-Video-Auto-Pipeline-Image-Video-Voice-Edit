# 10_檢查品管防穿幫 — 參考來源總表（58 份，實讀 58 份）

> 統計：共檢查 **58 份** 專屬來源。其中 **58 份全文讀完**、**0 份部分讀**、**0 份打不開**。有效已讀 **58 份**（≥50）。

| 編號 | 網址 | 種類 | 狀態 | 精華一句 | 被採用的寫法 |
|---:|---|---|---|---|---|
| 01 | https://www.bebeyond.tw/blog/how-to-create-ai-video-step-by-step-guide | 綜合流程（既有#01） | 全文讀完（4,030字元） | 最後一步檢查品管，發現單鏡瑕疵只局部重生該鏡、絕不重做整支影片 | 採用局部重做原則 |
| 02 | https://stopslopstudio.com/free-tools/movie-skill/ | 免費導演技能（既有#07） | 全文讀完（5,386字元） | 神級品管紀律：同一個錯誤連續重生 3 次仍失敗就換鏡頭方案，不無限燒額度 | 寫死「同錯 3 次必換方案」規則 |
| 03 | https://www.youtube.com/watch?v=HoHoXK9XDq0 | 專業教學（既有#16） | 全文讀完（2,862字元） | 先用 360p 低點數預覽抽驗動作與穿模，通過才升 720p/1080p，大幅省流量 | 採用低解析先行驗收省額度法 |
| 04 | https://www.youtube.com/watch?v=IlSsk4KPgT8 | 專業教學（既有#17） | 全文讀完（4,364字元） | 確認低解析預覽連戲無誤後再超分至 1080p/4K，把關雙圖鎖角色一致性 | 採用分階段把關流程 |
| 05 | https://www.youtube.com/watch?v=BApC78HIOLs | 專業教學（既有#19） | 全文讀完（5,195字元） | 純客觀逐鏡檢視原則：只記肉眼與數值實際看到的瑕疵，絕不腦補放水 | 作為 100 分客觀數值品管核心精神 |
| 06 | https://www.youtube.com/watch?v=GsxvFk4FwXY | 專業教學（既有#30） | 全文讀完（5,287字元） | 承認 AI 影片需多版本抽卡篩選淘汰，建立客觀淘汰門檻 | 納入抽卡篩選門檻 |
| 07 | https://github.com/yocchi12345jp/frameproof-video-qa/blob/main/skills/generated-video-auditor/SKILL.md | GitHub Skill | 全文讀完（9,264字元） | AI 生成影片專用品管 Skill：系統化自動檢空白幀、凍結幀、字幕時間、音訊完整、安全區與畫幅 | 整合為全自動檢查主清單 |
| 08 | https://github.com/huangzuomin/StoryboardDrivenAIVideo-open/blob/main/skills/storyboard-video-qc/SKILL.md | GitHub Skill | 全文讀完（8,694字元） | 分鏡驅動 AI 影片品管 Skill：區分「生成前先修」與「成片退回」，防範跨鏡漂移 | 採用分級退回機制 |
| 09 | https://github.com/kajisho5/qc-skill | GitHub Skill | 全文讀完（13,990字元） | 確定性媒體品管 Skill：用可重現程式數值而非主觀感覺判定合格與否 | 強化全數值化品管精神 |
| 10 | https://github.com/provenskills/media-qc | GitHub Skill | 全文讀完（2,093字元） | 四層品管清單：硬紅線一票否決 → 平台合規警示 → 生成瑕疵（手臉物理） → 美感優化 | 採用紅旗一票否決＋四層把關 |
| 11 | https://raw.githubusercontent.com/kamalbuilds/checkprint/main/qc/measure.py | GitHub 開源程式 | 全文讀完（25,074字元） | 實際 Python 廣播品管腳本：自動驗 EBU R128 響度容差與真峰值 ≤ -1.0 dBTP | 作為自動化響度檢核範本 |
| 12 | https://github.com/slhck/ffmpeg-quality-metrics | GitHub 開源工具 | 全文讀完（45,905字元） | 單指令以 FFmpeg 算出 VMAF、SSIM、PSNR 畫質客觀指標，抓轉檔糊化 | 納入畫質劣化客觀檢測 |
| 13 | https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/version3.x/module_usage/text_detection.md | GitHub 開源 OCR（免費） | 全文讀完（27,498字元） | PaddleOCR（PP-OCRv6）高速文字框偵測，可對每 0.5 秒抽幀自動抓出畫面 AI 亂字／招牌怪字 | 採用為 0.5 秒抽幀零亂字自動檢測引擎 |
| 14 | https://github.com/idealo/imagededup | GitHub 開源工具（免費） | 全文讀完（6,345字元） | 感知雜湊（pHash/dHash）自動抓出同一支影片中重複使用的靜圖或鏡頭素材 | 寫死「零重複素材」自動檢核 |
| 15 | https://github.com/arp7/idem | GitHub 開源工具（免費） | 全文讀完（13,038字元） | 支援圖片與影片的 pHash/dHash 重複偵測，即使微調亮度或裁切仍能抓出偷懶重複片段 | 強化跨鏡防重複檢核 |
| 16 | https://github.com/TIGER-AI-Lab/VideoScore/blob/main/benchmark/README.md | 學術開源基準 | 全文讀完（4,716字元） | AI 影片評分五大維度：視覺品質、時間連貫、動態幅度、文本對齊、物理合理性 | 納入 100 分客觀配分表維度 |
| 17 | https://github.com/bytedance/LatentSync | GitHub 開源專案 | 全文讀完（10,172字元） | 音畫對嘴同步技術與口型誤差驗證概念，對嘴鏡頭需嚴控毫秒誤差 | 納入說話鏡頭口型 ≤80ms 檢查 |
| 18 | https://github.com/Breakthrough/PySceneDetect | GitHub 開源工具（免費） | 全文讀完（7,881字元） | PySceneDetect v0.7.4 自動切點偵測，可精準算出成片平均鏡長（ASL）與檢驗有無忘記換鏡 | 採用自動量測平均鏡長與視覺變化頻率 |
| 19 | https://github.com/yigitkonur/subtitle-linter | GitHub 開源工具（免費） | 全文讀完（5,663字元） | 自動依 Netflix 標準檢查 `.srt`：抓長行、重疊時間碼、超速 CPS 與格式錯誤 | 列為免費字幕自動品管工具 |
| 20 | https://github.com/loganpendragonmultiverse/subtitle-timing-workbench | GitHub 開源工具（免費） | 全文讀完（3,357字元） | 驗證本地 SRT/WebVTT 時間軸並輸出 JSON 稽核報告，保留原始偏移紀錄 | 參考多語 CC 一致性稽核 |
| 21 | https://github.com/mahamed-yasser/srt-toolkit | GitHub 開源工具（免費） | 全文讀完（4,937字元） | 純 Python 標準庫抓雙語混入單檔、重疊 cue、錯誤編碼等常見字幕雷點 | 納入 23 國 `.srt` 編碼與單語檢核 |
| 22 | https://github.com/ShayHill/basic_colormath | GitHub 開源工具（免費） | 全文讀完（10,502字元） | 計算感知色差 ΔE2000（CIE 2000），比純 RGB 更準確量測相鄰鏡頭顏色跳動 | 納入跨鏡色彩漂移數值量測 |
| 23 | https://www.huntapi.com/toolbox/ffmpeg-quality-inspector | 技術文件（FFmpeg） | 全文讀完（643字元） | FFmpeg `blackdetect` 與 `freezedetect` 速查指令範例 | 收錄黑幀與凍結幀單行指令 |
| 24 | https://dev.to/masonwritescode/build-a-video-qc-gate-that-catches-black-frames-before-your-viewers-do-19j9 | 工程實戰指南 | 全文讀完（12,544字元） | 兩層自動品管門檻設計：Tier 1 `ffprobe` 秒驗結構 → Tier 2 FFmpeg 濾鏡串聯抓黑幀／凍結／靜音 | 採用兩層自動化品管架構 |
| 25 | https://www.gurdharam.com/blog/multimodal-judge-ai-video-quality-gate | 工程實戰指南（2026） | 全文讀完（8,825字元） | 2026 自動化上傳前品管門檻：確定性 FFmpeg 檢核串接多模態抽幀審核，攔截壞片上傳 YouTube | 驗證先跑程式數值再做抽幀目檢流程 |
| 26 | https://dev.to/demovexa/catch-black-frozen-and-silent-gaps-in-a-demo-video-with-ffmpeg-4a5g | 技術文件（FFmpeg） | 全文讀完（28,643字元） | 單次 FFmpeg 同時跑 `blackdetect`、`freezedetect` 與 `silencedetect` 的完整參數配方 | 寫入主品管一鍵指令 |
| 27 | https://www.ffmpeg-micro.com/blog/ffmpeg-blackdetect-find-black-frames-and-split-video-automatically | 技術文件（FFmpeg） | 全文讀完（13,252字元） | 詳解 `blackdetect=d=0.1:pix_th=0.05` 避免把暗場夜景誤判為黑幀 | 寫死防誤報參數 `d=0.1:pix_th=0.05` |
| 28 | https://ottverse.com/calculate-psnr-vmaf-ssim-using-ffmpeg/ | 技術文件（FFmpeg） | 全文讀完（8,229字元） | 以 FFmpeg 計算 VMAF/SSIM/PSNR 驗證匯出畫質無嚴重壓縮塊狀失真 | 參考畫質驗收基準 |
| 29 | https://www.movieencoder.com/guides/what-is-vmaf/ | 專業畫質指標指南 | 全文讀完（8,710字元） | VMAF ≥ 90 屬視覺無損、SSIM ≥ 0.95 屬高保真，清楚解釋三大客觀畫質指標 | 寫入畫質底線參考值 |
| 30 | https://ayosec.github.io/ffmpeg-filters-docs/6.1/Filters/Video/signalstats.html | 官方文件（FFmpeg） | 全文讀完（5,456字元） | FFmpeg `signalstats` 自動量測逐幀亮度（YAVG）、飽和度（SATAVG）與色相平均值 | 用於自動化跨鏡亮度/飽和漂移檢查 |
| 31 | https://www.forasoft.com/learn/audio-for-video/articles-audio/lip-sync-itu-r-bt-1359-tolerance-windows | 國際標準解讀（ITU-R） | 全文讀完（25,609字元） | ITU-R BT.1359 人眼音畫同步容忍窗：聲音超前 ≤45ms、落後 ≤125ms；鎖在 ±80ms 內絕對無感 | 提供口型與字幕 ≤80ms 國際權威依據 |
| 32 | https://sobalabs.ai/blog/netflix-prime-video-apple-delivery-qc/ | 串流平台 QC 標準 | 全文讀完（13,337字元） | 對照 Netflix/Prime/Apple 交片 QC：確定性規則抓硬錯誤（黑幀/響度/規範），模型抓語意瑕疵 | 強化規則檢查與抽幀目檢分工 |
| 33 | https://www.heyeddie.ai/learn/fundamentals/video-qc-checklist-before-delivery | 專業交片 QC 清單 | 全文讀完（15,055字元） | 交片鐵律：一定要檢查「匯出後的成品檔」，絕不可只看剪輯軟體時間軸就當過關 | 寫入使用說明書硬提醒 |
| 34 | https://help.clearcast.co.uk/en/article/qc-steps-failures-templates | 廣播 QC 官方指南 | 全文讀完（7,224字元） | 列舉廣播自動 QC 最常見退件原因：真峰值超標、安全區外文字、意外黑場與閃光 | 納入紅旗一票否決項目 |
| 35 | https://metavert.io/video-quality-control | 廣播 QC 標準（EBU） | 全文讀完（6,256字元） | 依 EBU Tech 3363 定義自動 QC 項目，將主觀品質轉成可重複執行的通過／退回標準 | 強化可量化打勾門檻 |
| 36 | https://dev.to/ertugrulmutlu/real-time-image-color-palette-extractor-a-deep-dive-into-k-means-lab-and-de2000-4eoi | 技術實作（Lab/ΔE2000） | 全文讀完（11,733字元） | 用 K-means＋CIE Lab＋ΔE2000 抽取每鏡主色盤並比對相鄰鏡色彩一致性 | 作為跨鏡色相 ≤5°／色溫 ≤200K 實作法 |
| 37 | https://cloud.tencent.com/developer/article/2661837 | 工業色彩檢測文章 | 全文讀完（7,883字元） | 指出純 HSV 在紅色 0°/360° 邊界有死區，工業級色差比對應搭配 Lab 空間避免誤判 | 寫入色彩漂移防誤報技巧 |
| 38 | https://qiita.com/kakuteki/items/9c318abcb51b9cc79257 | 技術實作（OpenCV HSV） | 全文讀完（4,540字元） | Python/OpenCV 以 HSV 色相差找出畫面突變區並過濾雜訊 | 作為相鄰鏡色相漂移檢核參考 |
| 39 | https://dev.to/linkguardtools/two-pass-ebu-r128-in-ffmpeg-hit-14-lufs-and-know-the-true-peak-you-actually-got-435n | 技術文件（FFmpeg） | 全文讀完（13,101字元） | 完片後必用 `ebur128=peak=true` 二次實測確認實際 LUFS 與真峰值，不能只信前一步設定 | 納入成品檔獨立實測響度步驟 |
| 40 | https://qiita.com/pocketkitdev/items/86cf52c8c93f1d44261e | 技術文件（FFmpeg） | 全文讀完（9,850字元） | 正確解析 FFmpeg `ebur128` 末尾 Summary 與 `loudnorm` JSON，處理靜音段 `-inf` 例外 | 避免自動品管腳本解析錯誤 |
| 41 | https://www.klingveedai.com/blog/fix-ai-video-artifacts.html | AI 影片瑕疵排查指南 | 全文讀完（6,922字元） | 分類 AI 影片三大穿幫：材質閃爍（flicker）、形變（morph）、空間扭曲（warp）與對應修法 | 寫入不合格局部重做指南 |
| 42 | https://www.35milimetre.com/blog/fix-ai-video-artifacts | AI 影片瑕疵排查指南 | 全文讀完（6,362字元） | 先分流：哪些可後製微調（色差/微抖）、哪些必須重生該鏡（亂字/多指/臉崩） | 直接寫進「不合格只重做哪裡」 |
| 43 | https://aiunpacker.com/guides/fixing-the-most-annoying-ai-video-problems-hands-faces-motion-and-flicker | AI 影片瑕疵指南（2026） | 全文讀完（20,537字元） | 2026 四大經典穿幫清單：多指變形、跨鏡換臉、動作穿模與背景閃爍的精準定位 | 納入物理無穿幫檢核細目 |
| 44 | https://konecz.com/en/blog/defeitos-do-3d-gerado-por-ia | AI 3D 影片瑕疵分析 | 全文讀完（4,485字元） | 點名 AI 3D 影片六大缺陷，第一名就是場景內憑空生出亂碼文字，必須逐幀過濾 | 強化 0.5 秒抽幀抓亂字硬紅線 |
| 45 | https://8frame.co/blog/ai-video-artifacts-explained | AI 影片瑕疵百科 | 全文讀完（12,907字元） | 完整定義物體漂移、光影跳變與紋理游動（texture swimming）等視覺破綻 | 納入抽幀目檢關鍵詞 |
| 46 | https://www.hardingfpa.com/ | 廣播安全標準（PSE） | 全文讀完（2,566字元） | Harding PSE 光敏性癲癇閃光標準：每秒不得超過 3 次大幅亮度閃爍，保護觀眾並防平台下架 | 寫入動作／助眠防閃光檢查 |
| 47 | https://video-audit.com/ | 免費閃光檢核工具 | 全文讀完（5,395字元） | 線上免費光敏閃爍檢測工具，對照全球五大廣播閃光標準 | 列為閃光安全備援檢查 |
| 48 | https://www.epilepsyassociation.com/epilepsyu/photosensitive-epilepsy-detection-for-hdr-from-venera | 專業安全標準資料 | 全文讀完（1,974字元） | 說明高對比／高亮度畫面急速切換對觀眾的刺激風險 | 特別強化助眠長片零閃白硬檢查 |
| 49 | https://github.com/albanie/shot-detection-benchmarks | GitHub 基準資料 | 全文讀完（5,140字元） | 比較 FFmpeg scene filter 與專用切鏡偵測工具準確率，佐證 PySceneDetect 優勢 | 確認切鏡量測工具選型 |
| 50 | https://github.com/Breakthrough/PySceneDetect/blob/main/website/pages/cli.md | 官方文件（PySceneDetect） | 全文讀完（13,782字元） | CLI 實戰指令 `scenedetect -i video.mp4 detect-content list-scenes` 自動輸出每鏡起訖秒數表 | 寫入平均鏡長自動驗收指令 |
| 51 | https://a2z.tools/subtitle-srt-validator | 免費字幕驗證工具 | 全文讀完（8,809字元） | 驗證 SRT 編號、時間碼語法、重疊、零長度與倒序錯誤 | 補充 23 國 `.srt` 格式驗證 |
| 52 | https://shotstack.io/learn/how-to-use-ffprobe/ | 技術文件（ffprobe） | 全文讀完（12,891字元） | 解析 `ffprobe` 精準分數幀率（如 `30000/1001`）與視音訊流規格 | 納入 Tier 1 結構驗證 |
| 53 | https://renderio.dev/blogs/ffprobe-tutorial | 技術文件（ffprobe 8.1） | 全文讀完（21,966字元） | FFprobe 8.1 完整 JSON 元資料檢查指令，一秒驗完編碼、解析度、色彩空間與取樣率 | 寫入主品管 Tier 1 指令 |
| 54 | https://qiita.com/ship_ifitworks/items/bf3933e07121868ae38a | 工程實作（Python 批次 QC） | 全文讀完（6,178字元） | Python 呼叫 `ffprobe -show_streams -show_format -of json` 批次抓出損壞檔與規格不符素材 | 採用批次自動化驗檔邏輯 |
| 55 | https://ourcodeworld.com/articles/read/1484/how-to-get-the-information-and-metadata-of-a-media-file-audio-or-video-in-json-format-with-ffprobe | 技術文件（ffprobe） | 全文讀完（9,749字元） | 以 `-v quiet -print_format json -show_format -show_streams` 取得乾淨 JSON 供程式判讀 | 寫入標準 JSON 參數 |
| 56 | https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills/skills/video-content-extractor/SKILL.md | GitHub Skill | 全文讀完（2,846字元） | 定時抽幀＋OCR 掃描並輸出結構化報告的 Agent Skill 範本 | 佐證 0.5 秒抽幀＋OCR 自動報表流程 |
| 57 | https://github.com/mk-fg/image-deduplication-tool | GitHub 開源工具 | 全文讀完（7,238字元） | 圖片感知雜湊去重實作與相似度門檻設定參考 | 佐證重複素材偵測門檻 |
| 58 | https://github.com/aetilius/pHash | GitHub 開源函式庫 | 全文讀完（9,437字元） | pHash 感知雜湊核心演算法，廣泛用於重複片段與版權指紋比對 | 提供零重複素材檢查演算法依據 |
