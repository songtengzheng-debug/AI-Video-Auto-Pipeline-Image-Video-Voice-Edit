# YT- 影片製作 Skill v6.0 — 精華步驟入口

> 版本：v6.0｜更新：2026-12-25｜本檔是唯一總入口。每一步都對應 `steps/` 裡的同名檔案。

## 給 AI 的讀取規則（省額度）

1. 開工**只讀**本檔 [`SKILL.md`](./SKILL.md) 與 [`steps/README_先看這個.md`](./steps/README_先看這個.md)。不要一次讀完整個 `steps/`。
2. **先選 1 種風格**：打開 [`steps/15_風格挑選庫.md`](./steps/15_風格挑選庫.md)，只挑 1 種。該檔的配對表會告訴你這支片要用哪一個**配音／音樂／剪輯／封面／特效**變體。
3. 之後**只打開當下需要的那一份步驟檔**。每份檔案開頭是白話繁體中文「使用說明書」，接著是主模板與 3–5 個變體。把 `【】` 換成自己的內容，整段複製給免費 AI。
4. 頻道名稱、定位、網址只存在自己的本機工作區，不要寫回這個公開倉庫。

每次開工前先更新到最新版：

```bash
git pull --ff-only origin main
```

## 硬規則（每支片都要守）

- **T-1 排程**：提前一天上傳並設排程公開，做好後不要立刻公開。
- **畫面只燒頻道主語言硬字幕**：中文頻道（長片與 Shorts）只燒繁體中文；英文頻道（長片與 Shorts）只燒英文；助眠長片不燒硬字幕。絕不把兩種語言疊在畫面上。
- **24 國語言 CC**：全頻道上傳 24 國語言 CC（照實註明：使用者清單實列 23 項）。
- **互動權限**：置頂留言可直接發；社群貼文與回覆觀眾一律先出草稿，等擁有者核准。
- **畫面 100% 零 AI 文字**：生圖、生影片、封面底圖都不准出現文字；封面大字一律後製加上。
- **人聲最大**：人聲永遠最大，音樂與環境音都不蓋過人聲。
- **字幕入點誤差 ≤ 80 ms**。
- **同支影片禁止重複使用同一張圖或同一段原片素材**。
- **舊式簡陋 HTML／SVG／GSAP 火柴人禁止**。要用程式寫動畫，只能走獨立倉庫：https://github.com/songtengzheng-debug/Code-Animation-Generator 。不走該倉庫時，畫面一律用 AI 圖片／影片模型生成。
- **只用免費工具**。付費方案可標明，但不購買。

---

## 步驟對照（每一步打開對應檔）

| 順序 | 做什麼 | 打開哪一份 |
| --- | --- | --- |
| 入口 | 白話使用說明 | [`steps/README_先看這個.md`](./steps/README_先看這個.md) |
| 開工前 | 先選 1 種風格，並鎖定配音／音樂／剪輯／封面／特效變體 | [`steps/15_風格挑選庫.md`](./steps/15_風格挑選庫.md) |
| 開工前 | 專業小抄：配色、角度、焦段、光線 | [`steps/16_專業小抄_配色角度焦段光線.md`](./steps/16_專業小抄_配色角度焦段光線.md) |
| 00 | 總流程地圖與硬規則 | [`steps/00_總流程地圖.md`](./steps/00_總流程地圖.md) |
| 01 | 選題拆爆款；30fps 數值量測 | [`steps/01_選題拆爆款.md`](./steps/01_選題拆爆款.md) ＋ [`tools/hook_metrics.py`](./tools/hook_metrics.py) |
| 02 | 寫劇本 | [`steps/02_寫劇本.md`](./steps/02_寫劇本.md) |
| 03 | 分鏡台詞 | [`steps/03_分鏡台詞.md`](./steps/03_分鏡台詞.md) |
| 04 | 角色／場景三視圖 | [`steps/04_角色場景三視圖.md`](./steps/04_角色場景三視圖.md) |
| 05 | 分鏡首幀圖 | [`steps/05_分鏡首幀圖.md`](./steps/05_分鏡首幀圖.md) |
| 06 | 影片生成 | [`steps/06_影片生成.md`](./steps/06_影片生成.md) |
| 06B | 圖片生成（三視圖與首幀以外的單張圖） | [`steps/06B_圖片生成.md`](./steps/06B_圖片生成.md) |
| 07 | 配人聲 | [`steps/07_配人聲.md`](./steps/07_配人聲.md) |
| 08 | 音樂音效 | [`steps/08_音樂音效.md`](./steps/08_音樂音效.md) |
| 09 | 剪輯字幕 | [`steps/09_剪輯字幕.md`](./steps/09_剪輯字幕.md) |
| 10 | 檢查品管防穿幫 | [`steps/10_檢查品管防穿幫.md`](./steps/10_檢查品管防穿幫.md) |
| 11 | 標題封面 | [`steps/11_標題封面.md`](./steps/11_標題封面.md) |
| 12 | 上傳復盤 | [`steps/12_上傳復盤.md`](./steps/12_上傳復盤.md) |
| 13 | 營利規則檢查 | [`steps/13_營利規則檢查.md`](./steps/13_營利規則檢查.md) |
| 14 | 打鬥特效（選用） | [`steps/14_打鬥特效.md`](./steps/14_打鬥特效.md) |

研究來源在 [`steps/research/`](./steps/research/)：每一步一份 `*_sources.md`（各 ≥50 份來源）。

---

## 自動驗片與製作程式

```bash
pip install -r scripts/requirements.txt
python3 -m playwright install chromium

python3 tools/hook_metrics.py ./local_video.mp4 --out ./analysis_out
python3 scripts/full_video_qa.py --video final.mp4 --out qa-out --language auto --zh-srt my-video.zh-Hant.srt --en-srt my-video.en.srt
python3 scripts/check_bilingual_srt.py --zh-srt my-video.zh-Hant.srt --en-srt my-video.en.srt
python3 scripts/mix_audio.py --narration narration.wav --bgm bgm.wav --bed-out bgm_sfx_only.wav --out mix.wav --lufs -16
python3 scripts/mix_dub.py --narration dub.es.wav --bed bgm_sfx_only.wav --out mix.es.wav --match-pacing --lufs -16
python3 scripts/render_visuals.py kenburns --image still.jpg --out kb.mp4 --duration 4 --aspect 16:9
python3 scripts/align_and_burn_subs.py --from-cues cues.json --video silent.mp4 --ass subs.ass --srt my-video.zh-Hant.srt --out burned.mp4 --language zh-Hant
```

| 程式 | 用途 |
| --- | --- |
| `tools/hook_metrics.py` | 30fps 爆點客觀數字量測 |
| `scripts/full_video_qa.py` | 全片自動驗片 |
| `scripts/check_bilingual_srt.py` | 檢查繁體中文與英文 .srt 是否逐條對齊 |
| `scripts/align_and_burn_subs.py` | 對齊字幕時間軸，並只燒頻道主語言的單語硬字幕 |
| `scripts/mix_audio.py` | 混音並輸出不含人聲的純配樂音效檔 |
| `scripts/mix_dub.py` | 把外語配音和純配樂音效檔合成多語音軌 |
| `scripts/render_visuals.py` | 靜態圖加緩慢推拉等基本動態 |

## 配套倉庫

- 程式寫動畫：[Code-Animation-Generator](https://github.com/songtengzheng-debug/Code-Animation-Generator)
- 原片＋動畫混剪：[Footage-Animation-Hybrid-Edit](https://github.com/songtengzheng-debug/Footage-Animation-Hybrid-Edit)

## 其他保留檔案

- [`docs/verified-open-source-engines.md`](./docs/verified-open-source-engines.md)：可用的開源引擎與授權參考。
- [`LICENSE`](./LICENSE)：MIT。

## 隱私

本倉庫為公開倉庫。所有檔案保持通用：不寫入真實人名、電子郵件、頻道名稱／帳號／網址、帳號暱稱或本機路徑。
