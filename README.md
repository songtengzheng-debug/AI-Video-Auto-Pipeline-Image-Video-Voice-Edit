# YT 影片製作共用經驗庫（v1.2）

> 最後更新：2026-12-19（v1.2）
> 權限規則：**只讀不改**——各頻道 AI 每次開工前先跑一次 `git pull` 讀取全隊最新踩雷與最佳實務；本倉庫由管理員於驗收後統一更新。

## 每次開工必做
```bash
git clone https://github.com/songtengzheng-debug/YT-.git ~/workspace/shared-playbook 2>/dev/null || git -C ~/workspace/shared-playbook pull --ff-only
```

開工後先讀 [`SKILL.md`](./SKILL.md)，再依工作流程製作與自檢。

## 檔案導覽
- [`SKILL.md`](./SKILL.md) — AI 影片製作入口：標準流程，以及各頻道回饋如何匯入本庫
- [`mistakes.md`](./mistakes.md) — 全隊真實踩雷禁區（嚴禁再犯）
- [`best-practices.md`](./best-practices.md) — 全隊實測有效最佳實務（互相學習）
- [`qa-checklist.md`](./qa-checklist.md) — 交片與上架前必過檢查表

## v1.2 重點
- 新增 `SKILL.md` 作為任何 AI 影片創作者的開工入口。
- 畫面與音樂必須 100% 版權安全；禁止連續播放官方預告／版權原片，禁止使用版權原聲或原曲。
- 配音須有敘事情緒；字幕每則嚴格 ≤ 2 行。
- 自檢必須覆蓋全片 `0:00` 到結尾，禁止只修審核者看過的開頭。
