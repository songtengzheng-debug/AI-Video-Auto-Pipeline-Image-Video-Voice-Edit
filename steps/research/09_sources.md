# 09_剪輯字幕 — 參考來源總表（59 份，實讀 58 份）

> 統計：共檢查 **59 份** 專屬來源。其中 **58 份全文讀完**、**0 份部分讀**、**1 份打不開**（#59 HTTP 500，不計入 50 門檻）。有效已讀 **58 份**（≥50）。

| 編號 | 網址 | 種類 | 狀態 | 精華一句 | 被採用的寫法 |
|---:|---|---|---|---|---|
| 01 | https://www.bebeyond.tw/blog/how-to-create-ai-video-step-by-step-guide | 綜合流程（既有#01） | 全文讀完（4,030字元） | 七階段收尾於剪輯與檢查，單鏡失敗局部替換不重剪整片 | 採用非破壞性分軌剪輯結構 |
| 02 | https://docs.google.com/document/d/1IVu0S4rzX5j4_frAjJvdy4KGcG8z8Z5Gr43c7nHjUJQ/edit?usp=sharing | 分鏡腳本（既有#05） | 全文讀完（1,103字元） | 30 秒 Vlog 範例示範逐鏡秒數與音樂過場對齊 | 採用時間軸節奏對表剪輯 |
| 03 | https://sites.google.com/site/wenyunotify/2026%E7%A0%94%E7%BF%92%E6%B4%BB%E5%8B%95/20261209%E9%B3%B3%E9%99%BD%E5%9C%8B%E5%B0%8F | 研習講義（既有#06） | 全文讀完（9,866字元） | 明確區分文生影／首幀／首尾幀素材後再進剪輯軟體分段拼接 | 採用首尾幀無縫接鏡拼接 |
| 04 | https://www.youtube.com/watch?v=fdDmrlzwqFg | 專業教學（既有#13） | 全文讀完（3,890字元） | 全免費長片流水線最後以 CapCut 合併影像、MiniMax 人聲與字幕 | 列 CapCut 免費剪輯選項 |
| 05 | https://www.youtube.com/watch?v=Nha-XRcxrPs | 專業教學（既有#23） | 全文讀完（5,341字元） | POV 一鏡到底靠首尾幀無縫接鏡與平滑轉場維持視覺連貫 | 採用首尾幀銜接剪法 |
| 06 | https://github.com/m-bain/whisperX | GitHub 開源工具（免費） | 全文讀完（16,257字元） | WhisperX 結合 wav2vec2 強制對齊，把逐詞字幕時間戳誤差壓至毫秒級 | 列為免費精準對齊工具 #1 |
| 07 | https://github.com/jianfch/stable-ts | GitHub 開源工具（免費） | 全文讀完（108,608字元） | stable-ts 修正 Whisper 漂移並支援用定稿腳本做強制對齊（forced alignment） | 採用定稿腳本強制對齊保證 ≤80ms |
| 08 | https://github.com/crone-ai/force-align-wordstamps | GitHub 開源工具（免費） | 全文讀完（6,568字元） | 示範以 source-of-truth 腳本強制對齊音檔產出零錯字逐詞時間戳 | 採用定稿文字對齊取代純盲轉 |
| 09 | https://github.com/6missedcalls/video-editing-skill/blob/main/SKILL.md | GitHub Skill | 全文讀完（3,537字元） | 自然語言驅動剪輯 Skill：去靜音跳剪、多樣式動態字幕與節奏加速 | 參考 Shorts 跳剪與字幕自動化 |
| 10 | https://github.com/renezander030/capcut-cli/blob/master/skills/capcut-edit/SKILL.md | GitHub Skill | 全文讀完（6,241字元） | CapCut/剪映 CLI Skill：程式化讀寫時間軸、字幕、音量與轉場動畫 | 參考自動化剪輯時間軸架構 |
| 11 | https://github.com/joshcirre/editing-videos/blob/main/SKILL.md | GitHub Skill | 全文讀完（7,853字元） | 優秀剪輯師原則：先判斷影片類型與情緒核心，再決定剪輯節奏而非千片一律 | 作為 5 種剪輯風格變體的核心依據 |
| 12 | https://github.com/m13v/video-edit/blob/main/SKILL.md | GitHub Skill | 全文讀完（4,860字元） | 先分析逐字稿鎖定故事高潮點，再用 FFmpeg 精準組裝成片 | 採用文本驅動（text-based）剪輯流程 |
| 13 | https://github.com/varghq/skills/blob/main/varg-video-edit-library/SKILL.md | GitHub Skill | 全文讀完（9,191字元） | 系統化收錄 J-cut、L-cut、match cut、speed ramp、whip pan 在 FFmpeg/CapCut 的實作與避坑 | 納入各剪輯變體的切鏡與轉場配方 |
| 14 | https://tech.ebu.ch/publications/r128 | 國際廣播標準（EBU） | 全文讀完（2,060字元） | EBU R128 正式標準定義整合響度（LUFS）、響度範圍（LRA）與最大真峰值（dBTP） | 採用國際響度度量標準 |
| 15 | https://jsm-loudness.com/articles/dbtp-true-peak-vs-sample.html | 專業音訊技術資料 | 全文讀完（5,863字元） | 解釋為何 0 dBFS 樣本峰值在轉 MP3/AAC 後會爆真峰值（inter-sample peaks），必須留 -1 dBTP 餘裕 | 寫死真峰值 ≤ -1.0 dBTP 硬規定 |
| 16 | https://chammusicboxremaster.com/en/blog/dbtp-vs-lufs-true-peak-ceiling | 專業音訊技術資料 | 全文讀完（2,401字元） | 區分 LUFS（感知平均響度）與 dBTP（真峰值上限），串流平台標準為 -1.0 dBTP | 寫入混音檢查雙指標 |
| 17 | https://www.dvbcontrol.com/guides/loudness-measurement/ | 專業廣播標準資料 | 全文讀完（11,628字元） | 比較 ITU-R BS.1770、EBU R128 與 ATSC A/85 演算法，確認 FFmpeg loudnorm 符合國際演算法 | 確認 FFmpeg loudnorm 權威性 |
| 18 | https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines | 官方規範（Netflix） | 全文讀完（9,421字元） | Netflix 字幕時間規範：入點落在聲音起音 1–2 幀內（24/30fps 約 33–83ms），最短顯示 ≥0.83s、最長 ≤7s | 直接驗證「字幕入點誤差 ≤80ms」硬規定 |
| 19 | https://subtitlegenerator.app/guides/subtitle-guidelines | 專業字幕規範對照 | 全文讀完（12,634字元） | 對照 Netflix/BBC/DCMP：橫屏每行 ≤42 英字（中文 ≤16 字）、直屏 9:16 每行 ≤25 英字（中文 ≤10 字） | 寫死橫屏與直屏每行字數上限 |
| 20 | https://cinemedia.media/tools/subtitle-limits.html | 專業字幕規範對照 | 全文讀完（4,471字元） | Netflix 成人 20 CPS、BBC 160–180 WPM 閱讀速度紅線，超過就觀眾看不完 | 寫入字幕閱讀速度上限 |
| 21 | https://meetwave.io/blog/subtitle-reading-speed | 專業字幕資料 | 全文讀完（13,993字元） | 2026 字幕可讀性標準：17–21 CPS、最多 2 行、禁止孤字換行（orphan words） | 寫入斷行與最多 2 行規則 |
| 22 | https://blossai.com/blog/cuts-per-second-editing-pace | 專業剪輯數據資料 | 全文讀完（9,861字元） | 實測剪輯速度是留存決策：快切利於高張力短片、反而傷害教學與沉思型內容 | 區分 Shorts 與紀錄片/助眠平均鏡長 |
| 23 | https://cutfa.st/en/blog/j-cut-l-cut-audio-transition-editing-cutfast-method-2026 | 專業剪輯教學 | 全文讀完（8,600字元） | J-cut（聲先畫 0.3–0.6s 進）與 L-cut（聲延畫 0.4–0.8s 留）消除硬切生硬感 | 寫死 J/L-cut 秒數標準 |
| 24 | https://editingmachine.com/blog/algorithmic-pacing-how-editing-affects-avd-average-view-duration | 專業留存分析資料 | 全文讀完（12,653字元） | 演算法留存節奏：長片每 3–6 秒需有視覺變化或鏡頭推進，前 3 秒不能無變化 | 納入長片與 Shorts 視覺變化頻率 |
| 25 | https://support.google.com/youtube/answer/13338784 | 官方文件（YouTube Help） | 全文讀完（6,114字元） | YouTube 官方多語音軌（Multi-language audio）指南：同支影片掛載多國配音擴大全球搜尋曝光 | 支撐 24 國（實列 23 語）多音軌交付 |
| 26 | https://support.google.com/youtube/answer/2734698 | 官方文件（YouTube Help） | 全文讀完（4,864字元） | YouTube 官方支援字幕檔規格：純文字 UTF-8 `.srt`/`.vtt` 供多語 CC 上傳，無須樣式標記 | 確認 24 國 CC 一律輸出純 UTF-8 `.srt` |
| 27 | https://support.google.com/youtube/answer/2734799?hl=en | 官方文件（YouTube Help） | 全文讀完（1,778字元） | YouTube 官方逐字稿撰寫建議：純文字換行分段清晰、無亂碼 | 確認 CC 文本清潔標準 |
| 28 | https://softphoria.com/tools/youtube-shorts-safe-zone | 專業實測資料 | 全文讀完（4,670字元） | 實機量測 1080×1920 YouTube Shorts UI 遮擋範圍，避免字幕被標題與讚按鈕吃掉 | 寫死 Shorts 字幕安全區像素 |
| 29 | https://theveltra.com/blog/youtube-shorts-safe-zone | 專業實測資料 | 全文讀完（10,103字元） | Shorts 字幕黃金安全區定位法：把字幕放在中下偏上區域，避開底部說明欄 | 寫入 ASS `MarginV` 數值 |
| 30 | https://www.createthat.ai/blog/reels-tiktok-shorts-safe-zones | 專業像素指南 | 全文讀完（5,101字元） | 2026 直屏三平台安全區像素對照，通用安全區可同時避開 Shorts/Reels/TikTok UI | 採用跨平台通用安全區邊界 |
| 31 | https://guides.avola.dk/youtube/shorts/ | 專業像素指南 | 全文讀完（1,124字元） | 明確數值：1080×1920 上留 **290px**、下留 **360px**、右留 **140px** | 直接寫死為 Shorts 安全區數字 |
| 32 | https://charj.it/blog/ffmpeg-loudness-normalization | 技術文件（FFmpeg） | 全文讀完（9,073字元） | 指出 1-pass `loudnorm` 是動態盲猜會呼吸抽動，正式成片必跑 2-pass | 強制規定 2-pass loudnorm |
| 33 | https://dev.to/masonwritescode/two-pass-loudness-normalization-with-ffmpeg-loudnorm-the-right-way-1nm3 | 技術文件（FFmpeg） | 全文讀完（7,971字元） | 完整 2-pass `loudnorm` 指令：Pass 1 印出 JSON 量測值，Pass 2 帶入精確線性增益 | 收錄為標準免費成片響度指令 |
| 34 | https://mitz17.com/en/blog/ffmpeg-loudnorm-guide/ | 技術文件（FFmpeg） | 全文讀完（10,971字元） | 詳解 `I=-14:TP=-1.0:LRA=11` 與輸出 `ar=48000` 避免 loudnorm 內部升頻至 192kHz 失真 | 寫死 `-ar 48000` 防止升頻異常 |
| 35 | https://framesfield.com/fixes/ffmpeg-loudnorm-audio-clipping-and-true-peak-rejection | 技術文件（FFmpeg） | 全文讀完（11,294字元） | 用 `linear=true` 雙趟正規化徹底解決 YouTube -14 LUFS 爆真峰值問題 | 寫入防爆音必備參數 `linear=true` |
| 36 | https://www.ffmpeg-micro.com/blog/ffmpeg-subtitles-filter-guide | 技術文件（FFmpeg） | 全文讀完（8,338字元） | FFmpeg `subtitles`/`ass` 濾鏡燒錄硬字幕完整參數與字型路徑避坑 | 採用 FFmpeg 免費燒錄單語硬字幕 |
| 37 | https://captionbolt.com/answers/burn-ass-subtitles-with-ffmpeg | 技術文件（FFmpeg） | 全文讀完（3,358字元） | `ffmpeg -i input.mp4 -vf ass=captions.ass` 用 libass 精準繪製描邊與陰影硬字幕 | 採用 `.ass` 鎖定字體描邊安全區 |
| 38 | https://ffmpeg-cookbook.com/en/articles/subtitles/ | 技術文件（FFmpeg） | 全文讀完（6,007字元） | FFmpeg 8.1 驗證之硬字幕與軟字幕燒錄對照指令 | 驗證最新 FFmpeg 語法可用 |
| 39 | https://www.allsubconverter.com/blog/ass-subtitle-styling-guide/ | 技術文件（ASS） | 全文讀完（9,358字元） | ASS 樣式精確規則：BGR 色碼（`&H00FFFFFF`）、黑描邊 2–3px、陰影 1–2px、對齊與 MarginV | 寫死硬字幕高對比可讀樣式 |
| 40 | https://dankdev.com/Blog/ffmpeg-add-subtitles | 技術文件（FFmpeg） | 全文讀完（19,665字元） | 比較硬字幕（燒入像素）與軟字幕（可開關音軌/CC）用途，嚴格區分單語硬字幕與多語 CC | 強化「畫面只燒單語＋24國走 CC」硬規則 |
| 41 | https://whoismatt.com/best-export-settings-for-davinci-resolve-for-youtube-with-free-export-presets/ | 專業匯出指南（DaVinci） | 全文讀完（4,116字元） | DaVinci Resolve 免費版 YouTube 4K/1080p 高畫質匯出設定 | 列 DaVinci Resolve 免費剪輯規格 |
| 42 | https://aurafocusstudio.com/youtube-export-settings-for-resolve-premiere-and-final-cut/ | 專業匯出指南 | 全文讀完（11,696字元） | 跨剪輯軟體 YouTube 匯出黃金值：H.264 High / 30fps / 48kHz AAC 320kbps / Rec.709 | 寫死成片匯出技術規格 |
| 43 | https://davinciresolveclub.com/davinci-resolve-youtube-export-settings/ | 專業匯出指南（DaVinci） | 全文讀完（17,979字元） | 強調鎖定 BT.709 色彩標記，避免上傳 YouTube 後畫面變灰跑色 | 寫死 `-colorspace bt709` 防跑色 |
| 44 | https://vaatik.com/blog/youtube-faceless-documentary-pacing-rules | 專業紀錄片剪輯資料 | 全文讀完（15,107字元） | 30 分鐘無露臉紀錄片節奏網格：章節每 3–5 分鐘換氛圍、單鏡 3.5–5.5 秒、留白防疲勞 | 寫入 V2 紀錄片沉穩變體參數 |
| 45 | https://story2board.com/blog/shot-timing-data-551-films | 專業電影實證數據 | 全文讀完（8,018字元） | 統計 551 顆真實電影鏡頭：情緒戲平均 4–7 秒，讓觀眾有時間感受表情與空間 | 寫入 V3 電影感情緒變體參數 |
| 46 | https://cutscore.io/blog/how-fast-should-i-cut-my-video | 專業剪輯節奏資料 | 全文讀完（10,167字元） | 剪輯速度取決於題材與能量：Shorts 1.5–2.5s、解說 3–5s、深度敘事 4–7s | 驗證五變體平均鏡長區間 |
| 47 | https://clippingcalc.com/guides/anime-edits-guide | 專業動畫剪輯資料 | 全文讀完（8,151字元） | 動畫剪輯關鍵在對準鼓點（beat sync）切鏡與動作銜接 | 寫入 V5 動畫／漫劇變體規則 |
| 48 | https://animeupdates.party/guide-sakuga-animation-techniques | 專業作畫剪輯資料 | 全文讀完（11,071字元） | 剖析作畫張力：衝擊幀（Impact Frames 1–3 幀）、動勢模糊與關鍵動作切點 | 寫入 V5 動畫動作切點細節 |
| 49 | https://www.mangaka.app/blogs/anime-comic-maker-motion-comic-animatics | 專業漫劇剪輯資料 | 全文讀完（36,222字元） | 漫劇（Motion Comic）動態時間表：鏡頭推拉關鍵幀＋分格停頓 1.8–3.5s 兼顧閱讀與爽感 | 寫入 V5 漫劇專屬節奏 |
| 50 | https://www.soundbridge.io/crossfade-editing | 技術文件（FFmpeg） | 全文讀完（12,104字元） | FFmpeg 交叉淡化（`xfade`＋`acrossfade`）精算偏移量，杜絕長片拼接後音畫漂移（AV Drift） | 寫入助眠長片慢溶防音畫漂移做法 |
| 51 | https://transcribenext.com/transcription-with-timestamps | 專業字幕技術資料 | 全文讀完（8,655字元） | 實測各轉錄格式時間戳精度差異，指出純段級時間戳易偏 >200ms 需詞級對齊 | 強化詞級強制對齊必要性 |
| 52 | https://gigagpu.com/fix-whisper-timestamp-alignment/ | 專業技術除錯指南 | 全文讀完（6,013字元） | 修復 Whisper 時間戳漂移、重疊段與漏字：啟用 VAD 靜音切分＋強制對齊 | 寫入字幕對齊除錯方案 |
| 53 | https://arxiv.org/html/2408.16589 | 學術論文（arXiv） | 全文讀完（30,079字元） | CrisperWhisper 論文證明標準 Whisper 在逐字時間戳有系統性偏差，經詞級邊界校正可精準至 50ms 內 | 提供 ≤80ms 技術理論依據 |
| 54 | https://github.com/francozanardi/pycaps | GitHub 開源工具（免費） | 全文讀完（10,248字元） | Python 開源動態硬字幕引擎，適合 Shorts 強調關鍵字動態高亮 | 提供 Shorts 免費動態字幕備援 |
| 55 | https://github.com/tmoroney/auto-subs | GitHub 開源工具（免費） | 全文讀完（12,919字元） | DaVinci Resolve 免費本機自動字幕外掛，支援多語系離線生成與時間軸直接導入 | 列 DaVinci 免費字幕插件 |
| 56 | https://github.com/oseiskar/autosubsync | GitHub 開源工具（免費） | 全文讀完（8,849字元） | 自動將外部 `.srt` 與成片音軌對齊消除整體時間偏移 | 列 24 國 CC 漂移修復工具 |
| 57 | https://github.com/denizsafak/AutoSubSync | GitHub 開源工具（免費） | 全文讀完（31,135字元） | 跨平台免費自動／手動字幕同步工具，批次校正多語字幕偏移 | 列多語 CC 批次校正方案 |
| 58 | https://cinemedia.media/tools/reading-speed.html | 專業字幕工具資料 | 全文讀完（5,009字元） | CPS（每秒字數）實算公式與超速拆行示範，確保觀眾一眼讀完不費力 | 寫入 CPS 拆行驗收標準 |
| 59 | https://gourmetflavorpairing.com/editing-patterns.html | 剪輯文章 | 打不開（HTTP 500 伺服器錯誤，0字元，不計入50） | 未讀到內容，已排除計數 | 未使用 |
