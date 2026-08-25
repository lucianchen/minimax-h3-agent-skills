# MiniMax H3 Agent Skills 与三引擎视频实践包

这个目录同时解决两件事：

1. 用 Agent Skill 按机器实测配置安装、验证 MiniMax H3 本地 ComfyUI 环境；
2. 用同一角色、同一创意和同一交付规格，在本地 MiniMax H3、Grok Imagine、即梦 Seedance 2.0 之间路由并比较视频结果。

本次完整实践统一为 **1280×720、16:9、24fps、约 10 秒**。三份可剪辑样片、参考图、提示词、UI 截图、成本口径和抖音剪辑脚本都在这个目录内。

## 目录

```text
skills/
  install-minimax-h3/             动态硬件探测、配置选择、安装与验证
  generate-minimax-h3-video/      视频规划、引擎选择、提示词适配、生成与 QA
practice/
  2026-08-24-three-engine-practice.md
  cost-comparison.md
  douyin-editing-brief.md
  voiceover-script.md
  prompts/                         三个引擎的实际提示词
  references/                      本次角色参考图
media/
  *-raw.mp4                        未改动原始样片
  *-720p.mp4                       横评和剪辑用统一规格样片
  contact-sheets/                  每条样片的 5 帧接触表
screenshots/                       三个工具的真实 UI 与费用凭证
```

## 两个 Skill

### `install-minimax-h3`

先运行 `scripts/probe_machine.py`，再按 GPU VRAM、系统内存、模型盘空间、PyTorch/CUDA、ComfyUI 类型与版本选择保守配置。内置五档路由：

- `quality-32gb`
- `balanced-24gb`
- `compatibility-16gb`
- `experimental-12gb`
- `cloud-only`

它不会把另一台机器的 5090 参数照搬过去，也不会默认覆盖原有 ComfyUI。旧版、非 Git 或有大量自定义节点的环境优先使用可回滚 sidecar。

### `generate-minimax-h3-video`

在影响隐私、费用、质量或等待时间的节点才让用户选择：

- 本地 MiniMax H3：多参考、隐私、可复现、批量迭代；
- Grok Imagine：单参考云端快速探索；
- 即梦 Seedance：中文提示词和创作者 UI；
- 三者横评：锁定参考图、创意节拍和交付规格后同时比较。

本地 H3 支持 T2VA、I2VA、FL2VA、L2VA、Ref2VA 路由，且包含官方工作流模板、渲染清单与媒体验证脚本。

## 本机验证结果

- GPU：NVIDIA GeForce RTX 5090，32GB
- RAM：61.56GiB
- PyTorch：2.12.0+cu130
- CUDA：13.0
- sidecar ComfyUI：0.33.0
- 本机推荐档：`quality-32gb`
- Ref2VA 五个模型文件：逐文件字节数验证通过
- 最终本地样片：1376×768、24fps、10.125 秒、20 步、非 Turbo
- 实测执行时间：11 分 42 秒
- 统一剪辑版：1280×720，一次中心裁切缩放

详细机器报告见 `practice/hardware-probe-5090.json`，完整实践见 `practice/2026-08-24-three-engine-practice.md`。

## 快速使用

```powershell
# 机器探测
python skills/install-minimax-h3/scripts/probe_machine.py --format markdown

# 安装后验证；参数按目标机器修改
python skills/install-minimax-h3/scripts/validate_install.py `
  --comfy-root C:\path\to\ComfyUI `
  --models-root C:\path\to\ComfyUI\models

# 视频元数据验收
python skills/generate-minimax-h3-video/scripts/verify_video.py `
  media/grok-imagine-720p.mp4 --width 1280 --height 720 --duration 10 --fps 24
```

## 成本口径

不要把“已有会员”或“本地运行”写成零成本。本包同时记录：

- 本地 H3 的电费与硬件摊销；
- Grok 的月费分摊与单次边际现金支出；
- 即梦的实际积分扣除与积分名义价值；
- 失败重试造成的追加成本。

本次可直接上屏的情景值：本地 H3 约 **¥0.15 电费**，若计示例硬件摊销约 **¥1.08/条**；Grok 当前 `$30/月`，按每月 30 条成功视频分摊约 **¥7.20/条**；即梦本次实扣 `140` 积分，名义价值约 **¥11.38**。所有假设见 `practice/cost-comparison.md`。

## 来源

- [MiniMax H3 官方仓库](https://github.com/MiniMax-AI/MiniMax-H3)
- [Comfy-Org MiniMax H3 模型仓库](https://huggingface.co/Comfy-Org/MiniMax-H3)
- [ComfyUI 官方仓库](https://github.com/Comfy-Org/ComfyUI)

云端价格与权益可能变化；本包截图记录的是 **2026-08-24 实际登录页面**，不要当作长期报价。

## License

本项目采用 [MIT License](LICENSE)。
