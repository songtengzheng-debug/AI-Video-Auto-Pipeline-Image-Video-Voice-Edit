# Specialist — Turnkey Channel Pipelines (v3.1)

Load this module when **launching a new hands-free traffic channel** or when an agent is tempted to run a ready-made end-to-end Shorts / long-form generator.

Turnkey kits can speed up assembly. They cannot replace this suite’s monetization floor. A generic automated upload is how channels land in YouTube’s Generic / Repetitive / Template-Mass-Produced Content trap.

Core Skills `01`–`08` still run. This specialist only helps the agent **choose and wrap** an upstream pipeline.

Upstream kits compared here:

- [ShadowByteEG/Roshi-Skills](https://github.com/ShadowByteEG/Roshi-Skills) (Muse video production)
- [asjadfar/youtube-long-video-automation](https://github.com/asjadfar/youtube-long-video-automation)
- [asjadfar/youtube-shorts-automation](https://github.com/asjadfar/youtube-shorts-automation)
- [NewGamer62/reddit-shorts-automation](https://github.com/NewGamer62/reddit-shorts-automation)
- [Ballistic99/TinyParadoxTV](https://github.com/Ballistic99/TinyParadoxTV)
- [afraimhossainruman/faceless-creator-kit-free](https://github.com/afraimhossainruman/faceless-creator-kit-free)

## v2.5 Monetization Wrapper Rule (mandatory)

Whenever any turnkey pipeline is used, the agent **must still inject**:

1. A unique channel-local `IP_BIBLE.md` copied from [`../../../templates/IP_BIBLE.template.md`](../../../templates/IP_BIBLE.template.md): 20% fingerprint locked, 80% blueprint `A/B/C/D` rotated.
2. Pre-Script 3 Non-Generic Seeds, then the Skill 08 **Line-Out Test ≥ 30%**.
3. Humanize pass from [`../humanize-writing-zh-en/SKILL.md`](../humanize-writing-zh-en/SKILL.md).
4. Suite picture rules: zero jitter, zero unintentional repeated footage, Visual Style Lock, Shorts 1.5–2.0 s minimum shots, no stamped HUD/overlay, no >10s solid-color text-swap opening, no fake decorative charts, no unrelated stock.
5. Single-line primary-language hard-sub (Tier B/C) plus dual `zh-Hant` + `en` `.srt` files with 1:1 cue timing.
6. [`../../../scripts/full_video_qa.py`](../../../scripts/full_video_qa.py) PASS and [`../../../scripts/check_bilingual_srt.py`](../../../scripts/check_bilingual_srt.py) PASS.
7. Unlisted / Private copyright check at 0 issues, both CC tracks uploaded, Top-20 title differentiation, Altered / Synthetic disclosure check.
8. Schedule on T-1 only after all four hard gates PASS. Immediate Public only for an explicitly requested same-day catch-up.
9. Archive `bgm_sfx_only.wav`, enable free YouTube Auto-Dubbing for every language Studio offers, and keep the single primary-language hard-sub plus dual `zh-Hant` / `en` CC rule unchanged.
10. Prefer original HTML/SVG programmatic scenes over a kit’s generic slideshow or stock-collage default.

If a turnkey default conflicts with that list, the suite wins. Do not ship the turnkey default “because the kit said so.”

## Comparison table

| Pipeline | Format | Topic source | Render stack | Best use | Watch-outs under this suite | Upstream |
| --- | --- | --- | --- | --- | --- | --- |
| Muse video production | Long-form, Shorts, ads, education, story | Brief + research; fact-check before lock | Agent-directed; tools discovered at runtime | Full producer workflow: hook, storyboard, sound map, captions, metadata | Kit waits on user confirmation and may stop before publish. This suite self-schedules on T-1 after gates PASS. Keep suite LUFS, CC, and IP rules. | [Roshi-Skills](https://github.com/ShadowByteEG/Roshi-Skills) |
| YouTube long-video automation | 16:9 long-form, multi-scene stitch | Channel format + evergreen lesson / guessing loop | Visual prompts → clip stitch with FFmpeg | Repeatable long-form episode factory with thumbnail + metadata checklist | Character-lock and scene-count templates are format study only. Do not copy another channel’s cast, titles, or approval-wait. Inject IP Bible + Line-Out + dual CC. | [youtube-long-video-automation](https://github.com/asjadfar/youtube-long-video-automation) |
| YouTube Shorts automation | 9:16, ≤ 60 s | One lesson or one guessing beat per Short | Portrait prompts → FFmpeg stitch | Fast Shorts companion to a long-form series | One lesson per Short is useful. Suite still requires standalone Short scripts, Tier C pacing, safe-zone hard-subs, and dual CC. | [youtube-shorts-automation](https://github.com/asjadfar/youtube-shorts-automation) |
| Reddit / story Shorts | 9:16 storytime | Public thread or supplied story text | TTS + card overlay + background plate + captions | Hands-free story Shorts when the source text is cleared | Gameplay loops and karaoke captions fail this suite. Rewrite the story in the host voice. Mute uncleared audio. No repeated background plate. | [reddit-shorts-automation](https://github.com/NewGamer62/reddit-shorts-automation) |
| Tiny Paradox true-story Shorts | 9:16, ~55–65 s | Weird-but-true story, two-source fact check | Code-drawn characters, 3D set, word-timed captions, chunked render | Animated true-story Shorts with still-check and frame-check | Gold karaoke captions and Remotion defaults do not replace Skill 04. Remotion license limits still apply. Keep suite hard-subs and CC. | [TinyParadoxTV](https://github.com/Ballistic99/TinyParadoxTV) |
| Faceless channel builder (free) | One locked format per channel | Outlier research, not calendar filler | Daily loop: research → script → voice → style lock → build → title/thumb | Launching a faceless channel and diagnosing click vs retention vs volume | Style tests that wait for a human still need a Module 07 preview log. Publish path stays Unlisted/Private → four gates on T-1 → Scheduled (`排程`). | [faceless-creator-kit-free](https://github.com/afraimhossainruman/faceless-creator-kit-free) |

## How to choose

- Need a producer checklist more than a renderer → Muse.
- Need a repeatable long-form episode skeleton → long-video automation, then wrap.
- Need a ≤ 60 s lesson Short → Shorts automation, then wrap, then Shorts safe-zone QA.
- Need storytime Shorts from a cleared text source → Reddit pipeline, then rewrite + wrap. Never paste the thread unchanged.
- Need animated true-story Shorts → Tiny Paradox methods for fact-check, still-check, and frame-check, then wrap.
- Need channel diagnosis before the next script → faceless preproduction analysis: click problem vs retention problem vs volume problem.

## Launch sequence for a new hands-free channel

1. Pull latest `main`. Read master [`../../../SKILL.md`](../../../SKILL.md).
2. Instantiate `IP_BIBLE.md`. Lock language, tier, palette, voice, thumbnail signature, and four blueprints.
3. Pick **one** format. Do not mix sleep, stickman, and storytime on one new channel. Use the differentiated cadence in Skill 06. Do not force 1 long video per day across every genre.
4. Choose at most one turnkey kit from the table. Treat it as an assembly aid.
5. Run Core `01`–`08` with the matching specialists from the master routing table.
6. Keep a local no-repeat ledger: topic, blueprint, hook type, opening visual rhythm.
7. After publish, use 48–72h CTR and retention. One packaging or hook change at a time (Module 07).

## Faceless diagnosis (before scripting)

Pull impressions, CTR, and average view duration when analytics exist.

| Bottleneck | Signal | First fix |
| --- | --- | --- |
| Click | Healthy impressions, weak CTR | Title + thumbnail. Do not just publish more of the same. |
| Retention | Healthy CTR, weak AVD / first-30s hold | Hook and pacing. |
| Volume | Weak impressions | Topic demand and searchability. |

A missing metric is unknown. Do not treat it as zero. Do not copy an outlier’s exact title.

## Turnkey failure modes this wrapper exists to stop

- Same Reddit card + looping background on every Short.
- Karaoke or stacked captions that break single-line QA.
- Auto-upload before copyright and dual CC checks.
- Waiting forever for a human approval after this suite’s gates already PASS.
- Shipping a kit’s default title formula that clones the Top-20 results.
- Treating a fact-check skip as “good enough for traffic.”
- Reusing one narrative outline because the kit only has one template.

## Handoff

After the wrapper is applied, continue the master pipeline at Skill 01. A turnkey MP4 that has not passed `full_video_qa.py`, bilingual SRT QA, copyright, and dual CC upload is unfinished.
