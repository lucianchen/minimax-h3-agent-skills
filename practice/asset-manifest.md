# 剪辑资产清单

## 必用

| 文件 | 用途 |
| --- | --- |
| `../media/minimax-h3-local-720p.mp4` | 本地 H3 统一版 |
| `../media/grok-imagine-720p.mp4` | Grok 统一版 |
| `../media/jimeng-seedance-720p.mp4` | 即梦统一版 |
| `references/jiaozi-hero-reference.jpg` | 统一角色/场景参考图 |
| `douyin-editing-brief.md` | 时间轴、包装、发布文案 |
| `voiceover-script.md` | 约 70 秒旁白 |
| `cost-comparison.md` | 费用公式与免责声明 |

## 证据与复现

- `../screenshots/`：真实 UI、工作流和费用截图，个人邮箱等无关信息已遮挡。
- `prompts/`：三种引擎的实际提示词。
- `storyboard.md`：确认后的 10 秒动作分镜。
- `hardware-probe-5090.json`：本机机器探测结果。
- `render-manifest-local-h3.json`：H3 输入文件哈希和渲染配置。
- `render-manifest-grok.json`、`render-manifest-jimeng.json`：云端输入、成本与结果路径记录。
- `media-inspection-*.json`：三条统一版视频的编码、尺寸、帧率、时长和音轨验收。
- `../media/contact-sheets/`：每条视频 1、3、5、7、9 秒附近的接触表。

## 原始备份

- `../media/minimax-h3-local-raw.mp4`：1376×768 原始 H3 输出。
- `../media/grok-imagine-raw.mp4`：Grok 原始下载。
- `../media/jimeng-seedance-raw.mp4`：即梦原始下载。

默认剪辑只用统一版。需要重新裁切或验证平台下载质量时才用 raw。
