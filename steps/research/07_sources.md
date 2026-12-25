# 07_配人聲 — 參考來源總表（62 份）

> 統計：共檢查 **62 份** 專屬來源。其中 **60 份全文讀完**、**1 份部分讀**（#08 需留信箱訂閱，未下載）、**1 份付費未購買**（#09 Gumroad $19，僅讀公開介紹頁）、**0 份打不開**。（另有 2 個 ElevenLabs 重導向重複網址已在抓取時去重，不重複計算。）

| 編號 | 網址 | 種類 | 狀態 | 精華一句 | 被採用的寫法 |
|---:|---|---|---|---|---|
| 01 | https://drive.google.com/file/d/1OC1uBzX33qsMwsG1KZ4etziqsEtIaG6Y/view | 提示詞庫（既有#10） | 全文讀完（2,275字元） | 中文秒數公式：秒數=中文字數÷4+2（無條件進位），單句≤30字、單鏡≤11秒，拆開乾淨人聲檔 | 採用字數與秒數對齊公式及單句長度上限 |
| 02 | https://www.youtube.com/watch?v=fdDmrlzwqFg | 專業教學影片（既有#13） | 全文讀完（3,890字元） | 全免費長片流程示範以 MiniMax 免費額度配人聲再進 CapCut 對軌剪輯 | 採用免費優先工具選型（Edge-TTS/MiniMax） |
| 03 | https://shorturl.at/1riYR | 提示詞庫（既有#14） | 全文讀完（13,881字元） | Fern 風格紀錄片旁白鎖定 155 WPM 語速、逐段 3–4 秒節奏與情緒推進 | 採用英文紀錄片 150–160 WPM 基準 |
| 04 | https://www.youtube.com/watch?v=cVoI28k46Xc | 專業教學影片（既有#27） | 全文讀完（3,925字元） | 口播人物需鎖定年齡區間（如 22–26 歲）與自然微表情，聲音須與外型年齡一致 | 採用角色年齡與聲域一致鎖定規則 |
| 05 | https://www.youtube.com/watch?v=JHKRbk-_ebQ | 專業教學影片（既有#29） | 全文讀完（5,554字元） | 建立角色表時同步固定聲線描述，避免跨集或跨鏡聲音飄移 | 採用跨鏡固定聲線卡（Voice Anchor） |
| 06 | https://aivideoschool.xyz/ai-video-school/consistent-ai-voices-text-prompts/ | 專業聲音資料（既有#35） | 全文讀完（3,442字元） | 聲音五要素公式：AGE（年齡）＋GENDER（性別聲域）＋TIMBRE（音色質地）＋TONE（語氣情緒）＋PACING（語速節奏） | 採用為人聲導演主模板核心五欄 |
| 07 | https://www.youtube.com/watch?v=OR56-kmegNc | 專業教學影片（既有#50） | 全文讀完（4,655字元） | 真人轉三欄角色表時將人物年齡、氣質與講話習慣一併寫死 | 採用角色表連動配音指令 |
| 08 | https://rourkeideas.com/downloads/elevenlabs-seedance-voices | 提示詞庫（既有#36） | 部分讀（需留信箱訂閱，未下載，448字元） | 公開頁列出角色聲音資產三件組：角色表＋聲音清單＋技能檔 | 採用角色聲音清單結構 |
| 09 | https://savage2024.gumroad.com/l/elevenlabs-prompt-pack | 提示詞庫（既有#37） | 付費、未購買（僅讀公開介紹頁，4,626字元） | 公開目錄指出配音三大控管：情境語氣模板、穩定度/相似度參數配方、破音與讀音排查 | 採用穩定度/相似度與讀音排查清單 |
| 10 | https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices | 官方文件（ElevenLabs） | 全文讀完（36,223字元） | Eleven v4/v3 不支援 SSML break，改用 Audio Tags 與標點控停頓；舊版 v2 用 `<break time="x.xs"/>` ≤3s 且不可過密否則加速破音；數字/日期需先正規化 | 採用分模型停頓語法與文字正規化硬規則 |
| 11 | https://elevenlabs.io/docs/help-center/product/speech-synthesis/text-to-speech/how-can-i-force-a-certain-pronunciation-of-a-word-or-name | 官方文件（ElevenLabs） | 全文讀完（1,132字元） | Eleven v3/v4 原生支援行內 IPA 音標；Flash/Turbo v2 支援 SSML `<phoneme>`，CMU 音標比 IPA 更穩定一致 | 採用專有名詞強制讀音雙軌（IPA/CMU＋字典） |
| 12 | https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4 | 官方文件（ElevenLabs） | 全文讀完（1,151字元） | Eleven v4/v3 用方括號 Audio Tags（如 `[curious]`、`[whispers]`、`[sighs]`）放在情緒切換點即時導戲 | 採用方括號行內情緒標籤寫法 |
| 13 | https://elevenlabs.io/docs/eleven-api/guides/how-to/text-to-speech/pronunciation-dictionaries | 官方文件（ElevenLabs） | 全文讀完（3,832字元） | 透過 Pronunciation Dictionary（PLS 檔或別名規則）統一專有名詞、地名、術語讀音，跨段零飄移 | 採用強制發音字典鎖定多音字與專名 |
| 14 | https://elevenlabs.io/blog/elevenlabs-audio-tags-list | 官方文件（ElevenLabs） | 全文讀完（14,936字元） | 完整整理 Eleven v4 超過 50 個 Audio Tags（情緒、語氣、語速、反應、口音），建議每句只放 1–2 個避免過度戲劇化 | 採用情緒標籤精簡原則（每句 ≤2 標籤） |
| 15 | https://elevenlabs.io/blog/how-to-add-pauses-in-ai-voiceover | 官方文件（ElevenLabs） | 全文讀完（6,311字元） | Eleven v4 三種可控停頓法：破折號 `—`（短頓）、刪節號 `...`（懸疑拖長）、`[pause]` 標籤（明確換氣停頓） | 採用標點＋標籤雙層停頓控時法 |
| 16 | https://elevenlabs.io/blog/v3-audiotags | 官方文件（ElevenLabs） | 全文讀完（13,602字元） | Audio Tags 101：自然語言方括號提示當作表演指導不會被唸出，須搭配自然口語斷句而非書面長句 | 採用口語短句＋表演指令分離寫法 |
| 17 | https://elevenlabs.io/blog/ssml-tags-explained | 官方文件（ElevenLabs） | 全文讀完（21,748字元） | 系統對照 SSML 各標籤（break/phoneme/prosody/say-as）與 ElevenLabs 各代模型相容矩陣 | 採用跨工具 SSML 相容性避坑規則 |
| 18 | https://elevenlabs.io/blog/eleven-v3-character-direction | 官方文件（ElevenLabs） | 全文讀完（5,795字元） | 角色表演導戲需給前文情緒脈絡（2–3 句上下文）而非只丟單句孤立生成 | 採用段落上下文連動生成防語氣斷層 |
| 19 | https://github.com/elevenlabs/skills/blob/main/text-to-speech/SKILL.md | GitHub Skill（官方） | 全文讀完（11,149字元） | ElevenLabs 官方 SKILL.md：預設 `eleven_v4`、90+ 語系、輸出取樣率 44.1/48kHz、長文分段保留前後語境 | 採用高取樣率輸出與長文分段策略 |
| 20 | https://github.com/Mikefluff/skills/blob/main/skills/voiceover-maker/SKILL.md | GitHub Skill | 全文讀完（7,848字元） | voiceover-maker Skill：先產出純文字導演腳本與工具參數，確認無誤才真正呼叫 API 燒額度 | 採用先審文本再生成之零浪費流程 |
| 21 | https://github.com/awesome-genmedia/skills/blob/main/text-to-speech/SKILL.md | GitHub Skill | 全文讀完（10,355字元） | 多語系 32 語 TTS Skill：統一管理 voice/speed/emotion/style 四參數 | 採用統一四參數介面 |
| 22 | https://github.com/scenario-labs/skills/blob/main/skills/scenario-elevenlabs/SKILL.md | GitHub Skill | 全文讀完（8,110字元） | 將人聲、配樂、音效拆成獨立工作流與檔案，絕不混在一起一次生成 | 強化「人聲最後獨立做」硬規則 |
| 23 | https://github.com/MengTo/Skills/blob/main/agent-skills/codex/elevenlabs-tts/SKILL.md | GitHub Skill | 全文讀完（3,699字元） | 用本地 Voice Profile 設定檔鎖定每次請求參數，不覆寫帳號全域設定 | 採用每頻道固定 Voice Profile 鎖聲線 |
| 24 | https://platform.openai.com/docs/guides/text-to-speech | 官方文件（OpenAI） | 全文讀完（13,339字元） | gpt-4o-mini-tts 用自然語言 `instructions` 控制口音/情緒/語調/語速；注意官方公告 tts-1/gpt-4o-mini-tts 將於 2027-01-06 退役改用 Realtime API | 採用自然語言導演指令並標註付費與退役風險 |
| 25 | https://docs.cloud.google.com/text-to-speech/docs/ssml | 官方文件（Google Cloud） | 全文讀完（37,773字元） | Google Cloud SSML 完整語法：`<break>`、`<say-as>`（日期/序數/縮寫）、`<sub>`（別名替換）、`<prosody rate/pitch>`、`<phoneme>` | 採用 `<say-as>` 與 `<sub>` 處理數字與專名 |
| 26 | https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types | 官方文件（Google Cloud） | 全文讀完（100,027字元） | 區分 Chirp 3 HD（自然對話）、Studio（旁白媒體）、Neural2 與 WaveNet 的支援語系與 SSML 支援度 | 採用依題材選聲線類型（旁白 vs 對話） |
| 27 | https://docs.cloud.google.com/text-to-speech/docs/basics | 官方文件（Google Cloud） | 全文讀完（5,968字元） | 無損輸出建議用 LINEAR16 (WAV 48kHz) 進後製剪輯，避免多次 MP3 轉檔損音質 | 採用 WAV 48kHz/24-bit 乾淨人聲母帶規格 |
| 28 | https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup | 官方文件（Microsoft Azure） | 全文讀完（2,764字元） | Azure/Edge SSML 總覽：可精準控制語速、音高、停頓、風格與發音詞典 | 作為 Edge-TTS 與 Azure 免費/低價主軸依據 |
| 29 | https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-voice | 官方文件（Microsoft Azure） | 全文讀完（46,690字元） | 詳列 `mstts:express-as` 情緒風格（narration-professional/documentary/calm/cheerful 等）與 `styledegree` (0.01–2.0) | 採用風格強度分級（0.8–1.3 避免過戲劇化） |
| 30 | https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-structure | 官方文件（Microsoft Azure） | 全文讀完（15,993字元） | SSML 文件結構 `<speak>`→`<voice>`→`<p>`→`<s>` 段落與句子邊界會自動產生自然換氣停頓 | 採用段落/句級邊界控換氣節奏 |
| 31 | https://docs.aws.amazon.com/polly/latest/dg/supportedtags.html | 官方文件（Amazon Polly） | 全文讀完（2,323字元） | 對照 Neural/Generative/Long-Form 引擎的 SSML 支援表，長片旁白需選 Long-Form/Neural 避免語調單調 | 採用長片穩定語調控管概念 |
| 32 | https://docs.aws.amazon.com/polly/latest/dg/say-as-tag.html | 官方文件（Amazon Polly） | 全文讀完（6,587字元） | `<say-as interpret-as="characters|cardinal|ordinal|date|time|unit">` 防止 AI 把年份/縮寫/單位唸錯 | 採用數字、年份、單位一律先轉口語中文/英文展開 |
| 33 | https://github.com/rany2/edge-tts | GitHub 開源工具（免費） | 全文讀完（1,951字元） | 100% 免費免 API Key 的 Microsoft Edge 神經網路語音 CLI：`--rate`、`--pitch`、`--volume` 與 `--write-subtitles` 自動吐時間碼 | 列為免費首選工具 #1（零額度消耗且自帶時間碼） |
| 34 | https://github.com/fishaudio/fish-speech | GitHub 開源模型（免費） | 全文讀完（10,946字元） | Fish Speech 開源多語 SOTA TTS，支援中英日韓零樣本聲音複製與自然韻律 | 列為本機開源備援參考 |
| 35 | https://github.com/resemble-ai/chatterbox | GitHub 開源模型 | 全文讀完（15,770字元） | 實讀確認：Chatterbox 已於 2026 年 8 月退役不再維護，不應列入主力推薦 | 主動淘汰退役工具，避免 Muse 踩雷 |
| 36 | https://github.com/QwenAudio/CosyVoice | GitHub 開源模型（免費） | 全文讀完（15,261字元） | 阿里 Fun-CosyVoice 多語系開源中文頂尖 TTS，原生支援中英混讀與自然情感指令 | 列為中文開源高精度備援 |
| 37 | https://github.com/nazdridoy/kokoro-tts | GitHub 開源工具（免費） | 全文讀完（8,263字元） | Kokoro-82M 輕量級免費本機 TTS CLI，支援多語系、聲線混合（blending）與長文快速合成 | 列為英文/多語本機零成本首選備援 |
| 38 | https://github.com/vra/modern-tts | GitHub 開源工具（免費） | 全文讀完（8,584字元） | 統一介面整合多套現代 LLM-TTS 本機模型，方便切換不綁死單一引擎 | 採用工具無關（provider-agnostic）導演格式 |
| 39 | https://platform.minimaxi.com/docs/guides/speech-t2a-websocket | 官方文件（MiniMax） | 全文讀完（8,952字元） | MiniMax `speech-2.8-hd`/`2.6-hd` 單次支援 10,000 字、300+ 音色、固定停頓控制、音高/語速/音量與多格式 WAV/MP3/FLAC | 列為中文自然度首選工具 #2（免費額度優先） |
| 40 | https://docs.cartesia.ai/build-with-cartesia/capability-guides/prompting-tips | 官方文件（Cartesia） | 全文讀完（10,320字元） | Cartesia Sonic 提示技巧：善用標準標點、破折號與短句、把複雜縮寫拼寫成可唸形式、避免連續全大寫 | 採用純文字前處理（去全大寫、展開縮寫） |
| 41 | https://docs.cartesia.ai/build-with-cartesia/capability-guides/tts | 官方文件（Cartesia） | 全文讀完（697字元） | Sonic 低延遲語音合成架構與多語系控制介面 | 參考多語系參數對照 |
| 42 | https://www.bland.ai/resources/tts-pronunciation-guide | 專業聲音資料 | 全文讀完（9,761字元） | 2026 TTS 發音三層解法：字典規則（最穩）→行內 IPA/SSML phoneme→同音拼寫改寫（respelling，最通用） | 採用三層發音鎖定階梯（同音改寫最通用） |
| 43 | https://synvoice.io/blog/text-to-speech-ssml-tags-guide | 專業聲音資料 | 全文讀完（14,857字元） | 實測 SSML prosody/break/emphasis 參數：語速調整 ±10% 內最自然，超過 ±20% 易失真機械感 | 採用語速微調上限 ±10%（0.90x–1.10x） |
| 44 | https://soniox.com/wiki/pronunciation-control-ssml | 專業聲音資料 | 全文讀完（8,478字元） | 比較 SSML、音標與上下文消歧對異讀字（heteronyms，如 read/lead、重/長）的控制效果 | 採用多音字強制標註＋發音鎖定清單 |
| 45 | https://freereadtext.com/en/guides/ssml-playbook-for-natural-narration | 專業聲音資料 | 全文讀完（6,416字元） | 自然旁白停頓數字配方：逗號 200–300ms、句號 450–600ms、段落轉場 700–900ms、懸念前停頓 350–500ms | 寫死為模板標準停頓毫秒數 |
| 46 | https://www.chant.net/support/documentation/voicemarkupkit/reference/w3c/prosody | 標準規範（W3C SSML） | 全文讀完（2,209字元） | W3C SSML `<prosody>` 標準定義 pitch（Hz/st/%）、rate（%）、volume（dB）之精確數值規範 | 採用 dB 與百分比標準單位 |
| 47 | https://umbrellacreators.com/blog/how-fast-should-you-talk-in-youtube-videos | 專業聲音資料（實測數據） | 全文讀完（12,298字元） | 大型 YouTube 頻道實測平均語速聚落於 179 WPM（快節奏留存高，但過快易累） | 採用 Shorts／快節奏時事 165–180 WPM 上限 |
| 48 | https://www.overseeros.com/blog/youtube-script-length-word-count | 專業聲音資料（實測數據） | 全文讀完（29,547字元） | 5–20 分鐘 YouTube 腳本字數與時長換算：150 WPM≈每分鐘 150 英字（約 230–250 中文字） | 採用精準字數與片長預算表 |
| 49 | https://youtubescribe.com/blog/words-per-minute-on-youtube | 專業聲音資料（實測 107 支片） | 全文讀完（11,076字元） | 實測 107 支 YouTube 影片：知識/紀錄片 145–165 WPM、故事/舒緩 115–135 WPM、高能解說 170–185 WPM | 採用分題材目標語速區間表 |
| 50 | https://www.explainroo.com/guides/words-per-minute-for-voice-over/ | 專業聲音資料 | 全文讀完（4,835字元） | 配音語速標準：教學/解說 130–150 WPM、電影旁白 120–140 WPM、商業快剪 160+ WPM | 交叉驗證分題材語速數值 |
| 51 | https://vois.so/blog/documentary-narration-pacing | 專業聲音資料 | 全文讀完（12,179字元） | 紀錄片配音關鍵在「留白」：每 15–20 秒留 0.8–1.2 秒讓畫面與觀眾消化，不可從頭唸到尾無喘息 | 採用段落留白呼吸節奏規範 |
| 52 | https://github.com/jitsi/jiwer/blob/master/docs/usage.md | GitHub 開源工具（ASR 檢核） | 全文讀完（3,888字元） | Python `jiwer` 計算 `wer(ref, hyp)` 與 `cer(ref, hyp)`，自動抓出插入/刪除/替換的錯字 | 採用為人聲零錯字自動驗收指令（WER/CER=0%） |
| 53 | https://github.com/TheStageAI/TheWhisper/blob/main/benchmark/README.md | GitHub 基準資料 | 全文讀完（8,070字元） | Whisper 各模型轉錄品質與速度基準，確認 large-v3/turbo 足以精準抓出 TTS 錯讀字 | 採用 Whisper large-v3/turbo 當反向聽寫品管 |
| 54 | https://github.com/Picovoice/speech-to-text-benchmark | GitHub 基準資料 | 全文讀完（40,565字元） | 跨引擎 ASR 錯誤率評測方法，強調標點/大小寫正規化後再算 WER 避免誤報 | 採用正規化後比對避免假陽性 |
| 55 | https://platform.openai.com/docs/guides/speech-to-text | 官方文件（OpenAI） | 全文讀完（49,558字元） | ASR 轉錄可傳 `prompt` 提供專有名詞表並輸出 word-level timestamps，同時驗證讀音與對嘴時間 | 採用詞級時間戳檢查口型與字幕誤差 |
| 56 | https://elevenlabs.io/docs/eleven-api/guides/how-to/speech-to-text/batch/keyterm-prompting | 官方文件（ElevenLabs） | 全文讀完（6,709字元） | STT Keyterm Prompting 提升專有名詞辨識準確率，避免驗收時把正確專名誤判為錯讀 | 採用專名表同步餵給 TTS 與 ASR |
| 57 | https://elevenlabs.io/docs/eleven-agents/customization/voice/pronunciation-dictionary | 官方文件（ElevenLabs） | 全文讀完（4,493字元） | 單次請求最多套用 3 份發音字典，建議按「品牌/人名」「地名」「術語/多音字」分檔管理 | 採用分類發音表管理 |
| 58 | https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-i-select-the-language-and-accent | 官方文件（ElevenLabs） | 全文讀完（2,036字元） | 多語模型由目標文本語種與聲線本身口音共同決定，24 國配音須選對應母語聲線防外國腔 | 採用 24 國多音軌配音防口音失真規則 |
| 59 | https://platform.minimaxi.com/docs/api-reference/api-overview | 官方文件（MiniMax） | 全文讀完（6,265字元） | MiniMax 平台同步/非同步語音合成規格總覽，支援無狀態高併發與長文處理 | 確認長片分段與整篇生成邊界 |
| 60 | https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance | 官方文件（MDN） | 全文讀完（4,236字元） | 瀏覽器標準語音介面 pitch (0–2)、rate (0.1–10)、volume (0–1) 基本參數概念 | 作為跨平台參數基準參考 |
| 61 | https://docs.cartesia.ai/build-with-cartesia/tts-models/sonic-3-5 | 官方文件（Cartesia） | 全文讀完（3,340字元） | Sonic 3.5/3.6 支援 42 語系與 <90ms 延遲，能自動依語境正確處理多音字與驗證碼 | 參考現代低延遲多語模型能力邊界 |
| 62 | https://docs.aws.amazon.com/polly/latest/dg/speak-tag.html | 官方文件（Amazon Polly） | 全文讀完（341字元） | 所有 SSML 文本必須以 `<speak>...</speak>` 根標籤包覆，否則引擎直接把標籤當文字唸出 | 寫入防呆檢查：絕不可把標籤唸出來 |
