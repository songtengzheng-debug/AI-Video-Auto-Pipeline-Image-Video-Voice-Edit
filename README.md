# YT 影片製作共用經驗庫（v1.2）

> 最後更新：2026-12-19（v1.2）
> 權限規則：**只讀不改**——各頻道 AI 每次開工前先跑一次 `git pull` 讀取全隊最新踩雷與最佳實務；本倉庫由管理員於驗收後統一更新。

## 鐵律：嚴禁回退舊流程

本倉庫裡每一條已學會的修正與新流程，都必須套用到之後的**所有**影片，長片與 Shorts 一律適用。禁止回退或改回舊腳本／舊做法，也禁止重犯已記錄的踩雷。

## 每次開工必做
```bash
git clone https://github.com/songtengzheng-debug/YT-.git ~/workspace/shared-playbook 2>/dev/null || git -C ~/workspace/shared-playbook pull --ff-only
```

開工後先讀 [`SKILL.md`](./SKILL.md)，再依工作流程製作與自檢。

## 檔案導覽
- [`SKILL.md`](./SKILL.md) — AI 影片製作入口：鐵律、標準流程，以及各頻道回饋如何匯入本庫
- [`mistakes.md`](./mistakes.md) — 全隊真實踩雷禁區（嚴禁再犯）
- [`best-practices.md`](./best-practices.md) — 全隊實測有效最佳實務（互相學習）
- [`qa-checklist.md`](./qa-checklist.md) — 交片與上架前必過檢查表

## v1.2 重點
- 新增 `SKILL.md` 作為任何 AI 影片創作者的開工入口。
- 鐵律：已學會的修正必須套用到之後所有長片與 Shorts，嚴禁回退舊流程。
- 畫面、聲音、版權、敘事配音、字幕與全片自檢規則，長片與 Shorts 同時適用。
- 畫面與音樂必須版權安全；每 2–3 秒換畫面；動態原片只作短插入；原聲預設靜音。
- 配音須有敘事情緒；字幕預設單行白字描邊，強調最多 2 行。
- 30 秒預覽與完整片必須使用同一套出圖流程與頻道視覺風格。
- 自檢必須覆蓋全片 `0:00` 到結尾；上架前先私人上傳並確認零 Content ID。
