# 08_音樂音效 — 參考來源總表（60 份，實讀 58 份）

> 統計：共檢查 **60 份** 專屬來源。其中 **56 份全文讀完**、**2 份部分讀**（#20 DiffRhythm 索引頁、#31 PreSonus 動態頁）、**2 份打不開**（#59、#60 pixflow.net 拒絕抓取，不計入 50 門檻）。有效已讀 **58 份**（≥50）。

| 編號 | 網址 | 種類 | 狀態 | 精華一句 | 被採用的寫法 |
|---:|---|---|---|---|---|
| 01 | https://docs.google.com/document/d/1IVu0S4rzX5j4_frAjJvdy4KGcG8z8Z5Gr43c7nHjUJQ/edit?usp=sharing | 分鏡腳本（既有#05） | 全文讀完（1,103字元） | 示範依影片情緒定調 BGM 與分鏡對齊，先定情感基調再生音樂 | 採用先定情緒曲線再生音樂 |
| 02 | https://github.com/j-q-khan/ai-toolbox-prompts/blob/main/ai-music/part-02/BUILD-PROMPT.md | 提示詞庫（既有#39） | 全文讀完（2,958字元） | 強制合規檢查：風格提示詞嚴禁包含真實藝人或樂團名，避免版權與平台擋件 | 寫死「禁真實藝人名」紅線 |
| 03 | https://github.com/j-q-khan/ai-toolbox-prompts/blob/main/ai-music/part-02/CODE.md | 提示詞庫（既有#40） | 全文讀完（5,341字元） | Suno v6 格式：Style 寫曲風+樂器+情緒+純樂器，結構框用 `[Intro]/[Build]/[Outro]` 控張力 | 採用 Suno 雙欄結構化寫法 |
| 04 | https://github.com/j-q-khan/ai-toolbox-prompts/tree/main/ai-music/part-02 | GitHub 資源包（既有#41） | 全文讀完（17,143字元） | 完整收錄 Suno 風格檢核表、官方參數與免藝人名合規詞彙庫 | 作為純樂器防人聲檢核依據 |
| 05 | https://www.youtube.com/watch?v=TA3A9XoOO8w | 專業教學（既有#42） | 全文讀完（2,001字元） | 電影環境配樂三層結構：主鋪底(dark cinematic pad)＋低頻共鳴(resonant drone)＋緩推弦樂 | 採用三層鋪底寫法 |
| 06 | https://www.youtube.com/watch?v=Xeir9Cd_zn0 | 專業教學（既有#43） | 全文讀完（1,609字元） | 助眠配樂詞：airy flute leads、distant glowing pads、ultra-slow evolving tone，無突發打擊樂 | 採用助眠變體核心配器 |
| 07 | https://github.com/schwepps/skills/blob/main/suno-music-creator/SKILL.md | GitHub Skill | 全文讀完（7,538字元） | Suno V5/Studio 專業工作流：把配器數量限在 3–4 種避免混音糊成一團 | 採用樂器數量 ≤4 硬上限 |
| 08 | https://github.com/regiellis/suno-songwriter-agent-skill | GitHub Skill | 全文讀完（9,987字元） | 結構化編曲筆記：明確寫出 Intro/Build/Drop/Outro 的動態起伏 | 採用分段動態曲線指令 |
| 09 | https://github.com/roohe/agentic-super-skills/blob/master/skills_library/suno-engineer/SKILL.md | GitHub Skill | 全文讀完（13,117字元） | 先判斷 `instrumental: true` 再組裝技術風格詞，防止背景樂意外長出歌聲干擾旁白 | 採用強制純樂器旗標檢查 |
| 10 | https://github.com/frankxai/creator-skills/blob/main/skills/music/suno-ai-mastery/SKILL.md | GitHub Skill | 全文讀完（10,445字元） | Suno 模型迭代快，不寫死舊版號，改鎖定「曲風＋和聲＋節奏＋BPM＋留白空間」五要素 | 採用五要素主模板結構 |
| 11 | https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/skills/suno-engineer/SKILL.md | GitHub Skill | 全文讀完（24,091字元） | 支援 Suno v6.1/v6/v6-mini 技術提示工程，詳列各曲風 BPM 與混音空間描述詞 | 採用各變體精準 BPM 區間 |
| 12 | https://elevenlabs.io/docs/overview/capabilities/music/best-practices | 官方文件（ElevenLabs） | 全文讀完（9,479字元） | Eleven Music 最佳實踐：用具體場景意圖＋配器＋節奏取代空泛形容詞 | 採用場景＋樂器雙鎖定 |
| 13 | https://elevenlabs.io/docs/help-center/product/core-capabilities/sound-effects/how-do-i-prompt-for-sound-effects | 官方文件（ElevenLabs） | 全文讀完（1,562字元） | SFX 提示詞寫法：主體材質＋動作＋錄音空間（如 footsteps on wet gravel, close mic, outdoor night） | 採用音效三段公式 |
| 14 | https://elevenlabs.io/docs/overview/capabilities/sound-effects | 官方文件（ElevenLabs） | 全文讀完（5,470字元） | 官方公告 `eleven_text_to_sound_v2` 將於 2027-03-01 退役，需改用 `eleven_text_to_sound_v3` 並控秒數與影響度 | 標註最新 v3 模型與秒數控制 |
| 15 | https://elevenlabs.io/docs/help-center/product/core-capabilities/music/are-there-any-best-practices-for-prompting-eleven-music | 官方文件（ElevenLabs） | 全文讀完（1,803字元） | 風格要具體（如 melancholic solo piano over warm ambient pads），避免籠統寫 cinematic music | 寫入錯誤寫法避坑 |
| 16 | https://stableaudio.com/docs | 官方文件（Stability AI） | 全文讀完（8,126字元） | Stable Audio 支援分軌（stems）獨立靜音/獨奏與精準秒數長度，適合配樂留出人聲空間 | 採用分軌留白思維 |
| 17 | https://github.com/facebookresearch/audiocraft/blob/main/docs/MUSICGEN.md | GitHub 開源模型（Meta） | 全文讀完（19,346字元） | MusicGen 32kHz 免費本機開源配樂模型，支援純文字與旋律條件生成 | 列為免費本機開源備援 |
| 18 | https://github.com/multimodal-art-projection/yue | GitHub 開源模型 | 全文讀完（23,483字元） | YuE2 開源完整歌曲生成模型，可本機零費用產出長段配樂 | 參考開源長段生成架構 |
| 19 | https://github.com/ACE-Music/ACE-Music-V1-Flash | GitHub 開源模型 | 全文讀完（18,144字元） | ACE Music V1 Flash 主打無縫循環（Loop）生成，適合長片與助眠無縫鋪底 | 採用無縫循環（seamless loop）需求 |
| 20 | https://github.com/ASLP-lab/DiffRhythm | GitHub 開源模型 | 部分讀（頁面僅簡短索引，348字元） | DiffRhythm 開源快速音樂生成專案入口 | 僅作開源生態參考 |
| 21 | https://help.udio.com/en/articles/10716541-prompt-like-a-master | 官方文件（Udio） | 全文讀完（3,946字元） | Udio 官方指南：曲風標籤＋情緒＋樂器組合，且系統不複製真實藝人聲線 | 交叉驗證無藝人名規則 |
| 22 | https://help.udio.com/en/articles/11166249-level-up-your-creations-with-guidance-tags | 官方文件（Udio） | 全文讀完（3,199字元） | Udio 方括號 Guidance Tags 精準控制轉折、純樂器段落與漸弱結尾 | 採用 `[Instrumental]`/`[Fade Out]` 標籤 |
| 23 | https://help.udio.com/en/articles/12232112-the-brick-method-making-udio-work-for-you | 官方文件（Udio） | 全文讀完（3,549字元） | Brick Method 積木法：按「曲風｜情緒｜配器｜節奏｜質感」模組堆疊，絕不亂堆形容詞 | 採用積木式短語提示結構 |
| 24 | https://creativehut.org/library/ambience-and-room-tone/ | 專業電影聲音資料 | 全文讀完（9,709字元） | 電影環境底噪（Room Tone）必須連貫跨鏡鋪底，避免剪接點出現突兀真空死寂 | 採用環境音跨鏡平滑銜接規則 |
| 25 | https://creativehut.org/library/balancing-music-under-dialogue/ | 專業電影聲音資料 | 全文讀完（9,351字元） | 人聲下方的配樂須靠音量自動化與閃避（Ducking）讓路，且配樂編曲不可與人聲搶中頻 | 採用自動閃避＋避開中頻樂器 |
| 26 | https://krotos.studio/blog/how-to-balance-music-and-sound-effects | 專業聲音設計資料 | 全文讀完（9,284字元） | 配樂與音效分頻分工：音效走短促瞬態點綴，與持續鋪底音樂錯開時間與頻段 | 採用音樂與音效錯頻錯時原則 |
| 27 | https://creativehut.org/library/setting-audio-levels-for-film/ | 專業電影聲音資料 | 全文讀完（9,164字元） | 電影混音電平基準：對白為主軸，環境音與配樂依電平表精準分層，不憑耳感亂拉 | 採用客觀電平表數字分層 |
| 28 | https://www.austenmenges.com/blog/sound-design-commercial-workflows | 專業混音資料 | 全文讀完（7,555字元） | 實務電平起點：環境音 -18 至 -24 dB、重點音效 -8 至 -12 dB、配樂依人聲下壓 | 採用分軌目標 dB 數字區間 |
| 29 | https://shop.meshplugins.com/blogs/the-hidden-sauce/how-to-sidechain-vocals | 專業混音資料 | 全文讀完（7,053字元） | 無感側鏈閃避（Sidechain Ducking）：人聲一出現配樂自動下壓、句尾立刻平順回彈 | 採用透明閃避參數 |
| 30 | https://indieleverage.com/guides/how-to-carve-space-in-the-beat-for-vocals | 專業混音資料 | 全文讀完（6,964字元） | 動態 EQ 挖出人聲口袋：在配樂 **1–4 kHz** 頻段衰減 **2–3 dB**，人聲不調大也超清楚 | 寫死 1–4 kHz 衰減 2–3 dB 硬數字 |
| 31 | https://www.presonus.com/blogs/home/how-to-prioritize-vocals-with-mix-ducking | 專業混音資料（PreSonus） | 部分讀（頁面動態載入僅抓到標題，230字元） | PreSonus 混音閃避以人聲優先概念頁 | 僅作側鏈優先概念佐證 |
| 32 | https://erikammann.com/articles/frequency-masking-and-dynamic-eq-clean-vocal-instrumental-mixes | 專業混音資料 | 全文讀完（16,790字元） | 頻率遮蔽（Frequency Masking）解方：鋼琴與厚重合成器若和人聲重疊 300Hz–3kHz 必糊，需動態 EQ 分離 | 寫入配樂避開厚重中頻銅管/主奏規則 |
| 33 | https://aimusicdaily.com/suno-prompt-tags | 提示詞庫（Suno v6） | 全文讀完（6,666字元） | 2026 Suno v6 結構標籤與自由文字風格欄完整對照表 | 採用 Suno v6 最新語法 |
| 34 | https://paddystudio.com/blog/suno-prompting-guide/ | 提示詞庫（Suno） | 全文讀完（9,399字元） | Suno 風格公式：Genre + Subgenre + Mood + Tempo(BPM) + Key Instruments + Mix Texture | 整合進主模板六段公式 |
| 35 | https://sunomusicai.com/suno-meta-tags/ | 提示詞庫（Suno） | 全文讀完（8,717字元） | Suno 方括號 Meta Tags 速查：用 `[Soft Intro]`、`[Minimal Beat]`、`[Ambient Outro]` 控配樂起伏 | 採用輕量結構標籤控起承轉合 |
| 36 | https://lyricsstudio.xyz/tools/suno-tags | 提示詞庫（Suno） | 全文讀完（12,046字元） | 172+ Suno 方括號標籤總表，含樂器獨奏、減弱、無聲過渡標籤 | 採用 `[No Vocals]` 與 `[Fade Out]` 標籤 |
| 37 | https://openmusicprompt.com/blog/suno-ai-metatags-guide | 提示詞庫（Suno） | 全文讀完（15,340字元） | 500+ Suno 專業製作標籤，包含 `[Warm Analog Mix]`、`[Wide Stereo Pad]` 等空間質感詞 | 採用寬立體聲鋪底讓出中央人聲位 |
| 38 | https://fuser.studio/articles/elevenlabs-sound-effects-guide | 提示詞庫（ElevenLabs SFX） | 全文讀完（10,155字元） | 實測 ElevenLabs SFX v2/v3：精準指定秒數（如 1.5s whoosh）、prompt_influence 0.3–0.5 最自然 | 採用短音效精準秒數控制 |
| 39 | https://help.layer.ai/articles/2194365955-prompt-elevenlabs-for-sound-effects | 官方教學（Layer） | 全文讀完（5,784字元） | 區分單次音效（one-shot）與持續環境底噪（ambience loop）的寫法差異 | 拆開「單次轉場音效」與「環境底噪」 |
| 40 | https://artyfile.com/blog/10-best-sources-for-free-bg-music-for-youtube-videos | 版權與授權資料 | 全文讀完（13,525字元） | 評比 10 大 YouTube 免費與付費配樂來源，YouTube Audio Library 零版權聲明最穩 | 列為免費無版權首選來源 |
| 41 | https://mubert.com/blog/pixabay-music-licence-content-id-claims | 版權與授權資料 | 全文讀完（15,856字元） | 重要避坑：Pixabay 雖標免費商用，但部分曲目仍進入 YouTube Content ID 會觸發聲明 | 寫入必存授權證明與 Content ID 避坑 |
| 42 | https://selektaudio.com/guides/is-freesound-safe-for-commercial-use | 版權與授權資料 | 全文讀完（12,561字元） | Freesound 商用安全原則：僅選 **CC0（公眾領域）** 音效，避開 CC-BY-NC 與未清權採樣 | 寫死 Freesound 只用 CC0 篩選 |
| 43 | https://sonilo.com/blog/comparisons/pixabay-music-sound-effects-alternatives-2026 | 版權與授權資料 | 全文讀完（20,213字元） | 2026 免費音樂音效平台授權對照，強調下載當下須留存授權證書與網址紀錄 | 加入授權登記表硬檢查 |
| 44 | https://mubert.com/blog/free-music-for-youtube-monetization-credit-content-id | 版權與授權資料 | 全文讀完（15,496字元） | YouTube 開營利頻道配樂規範：免費試用曲目常限非營利，必須確認商業營利授權 | 寫入開營利授權核對條目 |
| 45 | https://delord.it/en/music-for-sleep-when-the-silence-of-the-night-becomes-an-ally/ | 專業助眠音樂資料 | 全文讀完（13,066字元） | 助眠音樂關鍵：超慢節奏（45–60 BPM）、柔和低通濾波（切掉 >4 kHz 刺耳高頻）、零突發瞬態 | 寫死助眠變體 45–60 BPM 與低通濾波 |
| 46 | https://www.miraclefrequencies.org/post/sleep-music-frequency-listening-guide | 專業助眠音樂資料 | 全文讀完（17,226字元） | 助眠頻率配置：溫暖低頻鋪底＋極緩慢演進，全片響度壓在 -18 LUFS、動態範圍平緩不驚醒 | 寫死助眠成片 -18 LUFS 規則 |
| 47 | https://creativehut.org/library/processing-sound-effects-and-foley/ | 專業電影聲音資料 | 全文讀完（9,151字元） | 擬音（Foley）與音效後製：高通切除 80–100 Hz 雜訊、加短淡入淡出（10–30ms）防爆音 | 寫入音效 10–30ms 淡入淡出防喀噠聲 |
| 48 | https://isolate.audio/articles/film-sound-design | 專業電影聲音資料 | 全文讀完（21,895字元） | 電影聲音設計四層架構：Dialogue（對白）→Ambience（環境）→Foley/SFX（動作音效）→Music（配樂） | 強化四層分軌混音鐵則 |
| 49 | https://github.com/suno-ai-farm/awesome-ai-music-prompts/blob/main/README.md | GitHub 提示詞庫 | 全文讀完（8,378字元） | 跨平台（Suno/Udio/MusicGen/Stable Audio/Lyria）風格與情境提示詞總庫 | 參考跨工具通用純英文寫法 |
| 50 | https://github.com/ai-boost/awesome-prompts/blob/main/prompts/generative_audio_prompt_engineer.txt | GitHub 提示詞庫 | 全文讀完（16,067字元） | 專業生成音訊提示工程師系統提示：強制輸出 BPM、調性、配器、空間感與禁止元素 | 採用禁止元素（negative constraints）欄 |
| 51 | https://github.com/yzfly/awesome-music-prompts/blob/main/README.zh-CN.md | GitHub 提示詞庫（中文） | 全文讀完（6,488字元） | 中文整理的 AI 音樂生成提示詞範式，涵蓋配樂鋪底與端到端生成差異 | 協助中英文對照翻譯精準化 |
| 52 | https://www.ffmpeg-micro.com/blog/fixed-music-volume-is-a-compromise-ffmpeg-audio-ducking-isn-t | 技術文件（FFmpeg） | 全文讀完（12,055字元） | FFmpeg 免費自動閃避實戰：`asplit` 複製人聲軌餵給 `sidechaincompress` 自動壓低 BGM | 收錄免付費自動閃避標準做法 |
| 53 | https://ayosec.github.io/ffmpeg-filters-docs/4.4/Filters/Audio/sidechaincompress.html | 官方文件（FFmpeg） | 全文讀完（2,482字元） | FFmpeg `sidechaincompress` 參數精確定義：`threshold`、`ratio`、`attack`、`release`、`makeup` | 寫死免費側鏈閃避數值 |
| 54 | https://www.speaksay.com/blog/background-music-voiceover-mixing-guide-2026 | 專業混音資料 | 全文讀完（10,373字元） | 2026 無露臉頻道混音四大數字：人聲 -16 LUFS、配樂低於人聲 12–18 dB、動態壓縮 3:1、真峰值 ≤-1 dBTP | 採用為混音黃金四數字 |
| 55 | https://www.overseeros.com/blog/background-music-volume-under-voiceover | 專業混音資料 | 全文讀完（34,108字元） | YouTube 人聲下方 BGM 實戰音量：說話時 -26 至 -32 dBFS（比人聲低 12–18 dB），無聲過場才推回 -18 dBFS | 寫死說話段與無聲段雙電平 |
| 56 | https://3dphaseshift.com/youtube-twitch-14lufs-guide.html | 專業響度標準 | 全文讀完（10,528字元） | YouTube -14 LUFS 平台標準化實測：超過 -14 LUFS 會被強制壓低，留 -1.0 dBTP 餘裕防轉碼破音 | 寫死成片 -14 LUFS / -1.0 dBTP |
| 57 | https://unwrite.co/blog/music-under-speech-levels/ | 專業混音資料 | 全文讀完（4,982字元） | 語音下方音樂約低 18–20 dB 最不干擾理解，且手機喇叭測試必做（確認人聲不被吃掉） | 加入手機喇叭／單聲道聽感驗收 |
| 58 | https://pureaudioinsight.com/blogs/content-production/background-music-volume-how-loud-should-it-be | 專業混音資料 | 全文讀完（21,123字元） | 清楚對照教學/紀錄片/Vlog/助眠四類情境的 BGM dB 電平與淡入淡出秒數 | 採用各變體精確 dB 電平表 |
| 59 | https://pixflow.net/blog/ambient-sound-design-layering/ | 專業聲音資料 | 打不開（網站拒絕抓取，0字元，不計入50） | 未讀到內容，已排除計數 | 未使用 |
| 60 | https://pixflow.net/blog/sound-effects-layering/ | 專業聲音資料 | 打不開（網站拒絕抓取，0字元，不計入50） | 未讀到內容，已排除計數 | 未使用 |
