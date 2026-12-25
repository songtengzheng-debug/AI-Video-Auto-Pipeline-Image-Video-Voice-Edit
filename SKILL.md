# YT- 影片製作 Skill v5.0 — 99 分全套提示詞流程

> 版本：v5.0｜更新：2026-12-25｜本檔是唯一的總流程入口。每一步都對應 `prompts-99/` 裡的同名檔案。

## 分工優先順序（先讀這一段）

本倉庫 `YT-` v5.0 為全場唯一最新版。步驟順序與紅線以本份 `SKILL.md` 為主；實際提示詞、數字門檻與 50 組範本一律打開 `prompts-99/` 對應檔案執行。舊版 `handbooks/` 五份手冊已由 `prompts-99/` 取代並移除。

每次開工前先更新到最新版：

```bash
git pull --ff-only origin main
```

## 使用方式

1. 先讀 [`prompts-99/README_先看這個.md`](./prompts-99/README_先看這個.md)。
2. **先選風格**：打開 [`prompts-99/15_風格挑選庫.md`](./prompts-99/15_風格挑選庫.md) 只選 1 種風格；再從 [`prompts-99/16_專業小抄_配色角度焦段光線.md`](./prompts-99/16_專業小抄_配色角度焦段光線.md) 抄 1 行情緒數值。
3. 依 [`prompts-99/00_總流程地圖.md`](./prompts-99/00_總流程地圖.md) 的 00 → 13 順序做；有打鬥或特效才打開 14。
4. 把提示詞裡的 `【】` 換成自己的內容，整段複製給免費 AI。頻道名稱、定位、網址只存在自己的本機工作區，不要寫回這個公開倉庫。
5. 成品用下方 `scripts/` 與 `tools/hook_metrics.py` 輔助檢查，再逐條核對步驟 10 與步驟 13。

## 程式動畫規則

- **舊式簡陋 HTML／SVG／GSAP 火柴人與角色動畫禁止。**
- 要用程式寫動畫，只能走獨立倉庫的做法：「程式寫動畫的獨立做法放在另一個倉庫：https://github.com/songtengzheng-debug/Code-Animation-Generator」。
- 不走該獨立倉庫時，畫面一律用 AI 圖片／影片模型生成（對應步驟 04、05、06、06B）。

---

## 步驟對照（每一步打開對應檔）

| 順序 | 做什麼 | 打開哪一份 |
| --- | --- | --- |
| 開工前 | 先選風格 | [`prompts-99/15_風格挑選庫.md`](./prompts-99/15_風格挑選庫.md) |
| 開工前 | 專業小抄：配色、角度、焦段、光線 | [`prompts-99/16_專業小抄_配色角度焦段光線.md`](./prompts-99/16_專業小抄_配色角度焦段光線.md) |
| 00 | 總流程地圖、四大錨點、五大鐵律 | [`prompts-99/00_總流程地圖.md`](./prompts-99/00_總流程地圖.md) |
| 01 | 選題拆爆款；30fps 數值量測 | [`prompts-99/01_選題拆爆款.md`](./prompts-99/01_選題拆爆款.md) ＋ [`tools/hook_metrics.py`](./tools/hook_metrics.py) |
| 02 | 寫劇本 | [`prompts-99/02_寫劇本.md`](./prompts-99/02_寫劇本.md) |
| 03 | 分鏡台詞 | [`prompts-99/03_分鏡台詞.md`](./prompts-99/03_分鏡台詞.md) |
| 04 | 角色／場景三視圖（圖片提示詞） | [`prompts-99/04_角色場景三視圖.md`](./prompts-99/04_角色場景三視圖.md) |
| 05 | 分鏡首幀圖（圖片提示詞） | [`prompts-99/05_分鏡首幀圖.md`](./prompts-99/05_分鏡首幀圖.md) |
| 06 | 影片生成 | [`prompts-99/06_影片生成.md`](./prompts-99/06_影片生成.md) |
| 06B | 通用圖片提示詞 50 組 | [`prompts-99/06B_圖片提示詞50組.md`](./prompts-99/06B_圖片提示詞50組.md) |
| 07 | 配人聲 | [`prompts-99/07_配人聲.md`](./prompts-99/07_配人聲.md) |
| 08 | 音樂音效 | [`prompts-99/08_音樂音效.md`](./prompts-99/08_音樂音效.md) |
| 09 | 剪輯字幕 | [`prompts-99/09_剪輯字幕.md`](./prompts-99/09_剪輯字幕.md) |
| 10 | 檢查品管防穿幫 | [`prompts-99/10_檢查品管防穿幫.md`](./prompts-99/10_檢查品管防穿幫.md) |
| 11 | 標題封面 | [`prompts-99/11_標題封面.md`](./prompts-99/11_標題封面.md) |
| 12 | 上傳復盤 | [`prompts-99/12_上傳復盤.md`](./prompts-99/12_上傳復盤.md) |
| 13 | 營利規則檢查 | [`prompts-99/13_營利規則檢查.md`](./prompts-99/13_營利規則檢查.md) |
| 14 | 打鬥特效（選用） | [`prompts-99/14_打鬥特效.md`](./prompts-99/14_打鬥特效.md) |

研究來源見 [`prompts-99/research/00_連結總表.md`](./prompts-99/research/00_連結總表.md) 與 [`prompts-99/research/比對報告.md`](./prompts-99/research/比對報告.md)。

---

## 自動驗片與製作程式

檢查關卡中的技術項目，用下列程式輔助檢查（程式是輔助工具，最終以步驟 10、步驟 13 為準）：

```bash
pip install -r scripts/requirements.txt
python3 -m playwright install chromium

# 30fps 爆點客觀數字量測
python3 tools/hook_metrics.py ./local_video.mp4 --out ./analysis_out

# 全片自動驗片：閃爍、黑屏、重複畫面、音畫字幕對齊等
python3 scripts/full_video_qa.py --video final.mp4 --out qa-out --language auto --zh-srt my-video.zh-Hant.srt --en-srt my-video.en.srt

# 繁體中文與英文 .srt 時間軸對齊檢查（24 國語言字幕中的這兩條）
python3 scripts/check_bilingual_srt.py --zh-srt my-video.zh-Hant.srt --en-srt my-video.en.srt

# 其他製作工具
python3 scripts/mix_audio.py --narration narration.wav --bgm bgm.wav --bed-out bgm_sfx_only.wav --out mix.wav --lufs -16
python3 scripts/mix_dub.py --narration dub.es.wav --bed bgm_sfx_only.wav --out mix.es.wav --match-pacing --lufs -16
python3 scripts/render_visuals.py kenburns --image still.jpg --out kb.mp4 --duration 4 --aspect 16:9
python3 scripts/align_and_burn_subs.py --from-cues cues.json --video silent.mp4 --ass subs.ass --srt my-video.zh-Hant.srt --out burned.mp4 --language zh-Hant
```

| 程式 | 用途 |
| --- | --- |
| `tools/hook_metrics.py` | 30fps 爆點客觀數字量測 |
| `scripts/full_video_qa.py` | 全片自動驗片（畫質、重複素材、字幕與聲音對齊） |
| `scripts/check_bilingual_srt.py` | 檢查繁體中文與英文 .srt 是否逐條對齊 |
| `scripts/align_and_burn_subs.py` | 對齊字幕時間軸，並只燒頻道主語言的單語硬字幕 |
| `scripts/mix_audio.py` | 混音並輸出不含人聲的純配樂音效檔 `bgm_sfx_only.wav` |
| `scripts/mix_dub.py` | 把外語配音和 `bgm_sfx_only.wav` 合成多語音軌 |
| `scripts/render_visuals.py` | 靜態圖加緩慢推拉等基本動態 |

## 其他保留檔案

- [`docs/verified-open-source-engines.md`](./docs/verified-open-source-engines.md)：可用的開源引擎與授權參考（只作工具參考，不是流程）。
- [`LICENSE`](./LICENSE)：MIT。

## 隱私

本倉庫為公開倉庫。所有檔案保持通用：不寫入真實人名、電子郵件、頻道名稱／帳號／網址、帳號暱稱或本機路徑。
