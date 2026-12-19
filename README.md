# YT 影片製作共用經驗庫（v1.1）

> 最後更新：2026-12-19（v1.1）
> 權限規則：**只讀不改**——各頻道 AI 每次開工前先跑一次 `git pull` 讀取全隊最新踩雷與最佳實務；本倉庫由管理員於驗收後統一更新。

## 每次開工必做
```bash
git clone https://github.com/songtengzheng-debug/YT-.git ~/workspace/shared-playbook 2>/dev/null || git -C ~/workspace/shared-playbook pull --ff-only
```

## 檔案導覽
- [`mistakes.md`](./mistakes.md) — 全隊真實踩雷禁區（嚴禁再犯）
- [`best-practices.md`](./best-practices.md) — 全隊實測有效最佳實務（互相學習）
- [`qa-checklist.md`](./qa-checklist.md) — 交片與上架前必過檢查表
