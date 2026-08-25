# 2026-08-24 实践：同一角色的三引擎 10 秒动作 PV 横评

## 1. 目标与结论先行

目标是让“饺子”在夜樱庭院完成一段折扇动作片 PV，并用同一创意比较：

1. 本地 MiniMax H3 Ref2VA；
2. Grok Imagine Agent；
3. 即梦 Seedance 2.0 Agent。

公平规格锁定为 **16:9、1280×720、24fps、约 10 秒、带音频**。人物、服装、金龙折扇、夜樱庭院、动作节拍与收尾标题意图保持一致；三个工具使用各自更合适的提示词语法，不做字面完全相同的“伪公平”测试。

这轮单样片观察没有绝对冠军：

- **Grok**：主体与道具最容易读清，身份稳定，成片最接近“直接能看”的云端版本；
- **即梦**：人物动作与高速弧绕最激进，动作冲击感强，但高速段更容易出现姿态或空间夸张；
- **本地 H3**：控制链最完整、可复现性最高，20 步版解决了低步数样片的模糊和迟缓，但需要 32GB 级显存、模型盘空间与更长等待。

以上只是本次角色与提示词下的单样片结论，不是通用模型排行榜。

## 2. 创作基准

- 角色：成年东亚女性，长直黑发、九头身、白黑钴蓝轻战术裙装、黑色护臂手套与长靴。
- 道具：一把白色半透明金龙折扇，禁止复制、消失或变成刀剑。
- 场景：夜间传统庭院、红灯笼、樱花、湿润石地、深蓝夜色。
- 核心风格：冰蓝动作版式、电影级写实、人物动作与镜头动作交错。
- 动作原则：切镜落在触地、髋部换向、折扇击打或遮挡瞬间；高速运镜后必须刹停并重新锁住主体。
- 参考图：`references/jiaozi-hero-reference.jpg`。
- H3 额外正脸参考：`references/jiaozi-identity-front.png`。
- 完整分镜：`storyboard.md`。

## 3. 本地 MiniMax H3

### 环境

| 项目 | 实测值 |
| --- | --- |
| GPU | RTX 5090 32GB |
| RAM | 61.56GiB |
| PyTorch | 2.12.0+cu130 |
| CUDA | 13.0 |
| ComfyUI | 0.33.0 sidecar |
| 本机档位 | `quality-32gb` |
| 模型盘剩余 | 1129.04GiB |

采用 sidecar，而不是覆盖原 ComfyUI：新核心只负责 H3，复用原模型库，首次稳定路径禁用第三方 custom nodes，仅监听 `127.0.0.1:7777`。

### 模型与工作流

Ref2VA 五个文件逐个验证字节数，总量约 44.4GB：

- `minimax_h3_ref2va_pruned_int8_convrot.safetensors`
- `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`
- `minimax_h3_video_vae_fp16.safetensors`
- `minimax_h3_audio_vae_fp32.safetensors`
- `minimax_h3_ref2va_turbo_4step_v01_comfyui_bf16.safetensors`

官方 Ref2VA 工作流已放入 `skills/generate-minimax-h3-video/assets/workflows/`。总览见 `../screenshots/04-comfyui-h3-ref2va-workflow-overview.png`，模型、参考图、采样、解码和视频节点近景见 `../screenshots/05-comfyui-h3-ref2va-core-settings.png`。

### 最终参数与结果

| 参数 | 值 |
| --- | --- |
| 模式 | Ref2VA |
| Turbo LoRA | 关闭 |
| Steps | 20 |
| Seed | `830274619` |
| 实际分辨率 | 1376×768 |
| 实际帧数 | 243 |
| 实际时长 | 10.125 秒 |
| 帧率 | 24fps |
| 音频 | AAC 32kHz stereo |
| 完整节点时间 | 11 分 42 秒 |
| Prompt ID | `657950ba-c83b-4799-8d02-38adeadbdf30` |

原始文件为 `../media/minimax-h3-local-raw.mp4`，一次中心裁切缩放后的横评版为 `../media/minimax-h3-local-720p.mp4`。14 个时间点抽帧通过；冲刺帧的脸比定格稍软，但没有明显多肢、折扇复制或武器变形。

### 复现步骤

1. 运行安装 Skill 的 `probe_machine.py`；
2. 按建议档位准备 sidecar、模型目录和启动参数；
3. 用 `validate_install.py` 检查模型字节数与 H3 节点；
4. 先做 864×480、5 秒、4 步 Turbo smoke；
5. 再只改变分辨率、时长、步数、参考数量中的一个变量；
6. 最终 20 步非 Turbo 生成；
7. 用 `verify_video.py` 和关键时间点抽帧验收；
8. 截图后停止 localhost 服务。

## 4. Grok Imagine

### 输入与设置

- 只上传 `references/jiaozi-hero-reference.jpg`；不再传正脸 Picture 1。
- Agent/Video 路径。
- 720p、10 秒、16:9、音频开启。
- 提示词使用 `<Subject 1>`、`<Subject 2>`、`<Subject 3>` 内部别名，并统一写成 `the uploaded reference image`。
- 完整提示词：`prompts/grok-imagine-prompt.md`。

结果页见 `../screenshots/01-grok-imagine-result-ui.png`。下载文件验证为 1280×720、H.264、24fps、241 帧、10.0417 秒，带 AAC 48kHz stereo；原始与统一版分别为 `../media/grok-imagine-raw.mp4` 和 `../media/grok-imagine-720p.mp4`。

### 费用

登录页显示当前方案为 SuperGrok `$30/月`，并包含 720p 视频能力，见 `../screenshots/06-grok-supergrok-current-plan.png`。页面没有展示本次任务的单次扣费，因此不能声称“一条就是 $0”：

- 会员额度内的单次边际现金支出：$0；
- 月费分摊：`$30 ÷ 当月成功成片数`；
- 30 条/月时约 $1/条，100 条/月时约 $0.30/条；
- 生成失败或触发限额仍占用时间与配额，需另记重试次数。

## 5. 即梦 Seedance 2.0

### 输入与设置

- 上传 `references/jiaozi-hero-reference.jpg`。
- Agent 模式，Seedance 2.0 全能参考。
- 720p、10 秒、16:9。
- 中文主提示词 1763 字符，负面限制 172 字符，合计 1936，小于当时 2000 字符限制。
- 完整提示词：`prompts/jimeng-seedance-prompt.md`。

生成页与结果见 `../screenshots/02-jimeng-seedance-generation-ui.png`；实际扣费见 `../screenshots/03-jimeng-cost-140-credits.png`。下载文件验证为 1280×720、H.264、24fps、241 帧、10.0417 秒，带 AAC 44.1kHz stereo。

### 费用

本次实际扣除 **140 积分**。2026-08-24 登录会员页显示高级会员积分换算约 `¥10=123 积分`，见 `../screenshots/07-jimeng-membership-credit-pricing.png`：

`140 × ¥10 ÷ 123 ≈ ¥11.38`

这是积分的名义价值；若积分已经随会员包到账，点击生成时的新增现金支出仍可能是 0。重跑一次通常意味着再消耗一次对应积分，所以要在剪辑表中记录重试。

## 6. 媒体与单样片观察

三条统一版都通过以下门槛：1280×720、24fps、时长在 10±1 秒内、H.264 视频、AAC 立体声音轨。接触表位于 `../media/contact-sheets/`。

| 观察项 | 本地 H3 | Grok | 即梦 |
| --- | --- | --- | --- |
| 身份稳定 | 定格强，高速脸略软 | 本轮最好 | 稳定，但大运动时有夸张风险 |
| 动作与运镜 | 追拍、wipe、冲刺链完整 | 清楚、克制、可读 | 最激进，弧绕与腾挪更强 |
| 主体清晰度 | 20 步明显改善 | 本轮最好 | 中等，高速背景更强烈 |
| 道具保持 | 单一折扇，龙纹稳定 | 稳定 | 大动作中需重点检查扇形 |
| 可复现性 | 最高，保留 seed/工作流 | 低，服务端黑盒 | 中低，UI 与模型版本会变 |
| 主要代价 | 等待、显存、模型盘 | 月费与配额 | 实际积分扣除 |

## 7. 这次最重要的经验

1. **先定参考职责。** H3 用一张全身环境图控制身材、服装、道具与场景，再用正脸图只补身份；Grok 和即梦单参考时避免多图互相拉扯。
2. **动作和运镜要有因果。** 不是堆“whip-pan、orbit、zoom”，而是脚掌触地触发切镜、折扇遮挡触发反打、冲刺掠镜触发甩切。
3. **快动作不等于整帧糊。** 提示词要指定主体清晰、只允许背景和动作边缘产生方向性模糊，并要求每次高速镜头明确刹停。
4. **不要用 4 步 smoke 代表最终质量。** 它只验证节点、显存与管线；最终比较使用 20 步非 Turbo。
5. **成本必须拆账。** 本地算电费和折旧，会员算月费分摊，积分算实际消耗，三者都要记录重试。
6. **文字最好后期加。** 本次刻意测试了 `JIAOZI`，但正式片应在剪辑软件中叠字，以保证拼写、版式与安全区。

## 8. 剪辑电脑交接

先读 `douyin-editing-brief.md`，再读 `voiceover-script.md`。主素材使用三个 `*-720p.mp4`，不要混用 `*-raw.mp4`；raw 只用于放大、二次裁切或核对。UI 证据使用 `screenshots/`，成本图只采用 `cost-comparison.md` 中带假设的数字。

