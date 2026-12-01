> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 高频报错与排查

按"现象 → 原因 → 处理"的顺序排列，都是内置节点链路上最常见的几类。

## 显存相关

**CUDA out of memory**

显存不够。先降尺寸而不是降步数——显存占用与分辨率近似平方关系，1024 降到 768 就能省下三分之一以上。

依次尝试：降分辨率 → 减少 batch_size（EmptyLatentImage 的 batch）→ 换 fp8 权重 → 在启动参数里加 `--lowvram` 或 `--medvram`。SDXL 起步建议 1024×1024 单张，Flux 建议 fp8 版本。

**RuntimeError: Allocation on device**

同样是显存问题，但更常见于视频模型（Wan、LTXV）的长帧序列。把帧数（length）减半通常能立刻跑起来；帧数要满足模型的 `4n+1` 约束。

## 连线与类型

**两根线连不上 / 端口变灰**

类型不匹配。`IMAGE` 不能接 `LATENT`，中间必须有 `VAEEncode` 或 `VAEDecode`。把鼠标停在端口上，浮层会写类型名。

**Required input is missing**

有必填的连线口没接。节点上红色高亮的输入口就是缺的那个；`positive` / `negative` 这类条件口最容易漏。

**KSampler 报 conditioning 尺寸不匹配**

模型家族搞混了。SD1.5 的条件不能喂给 SDXL 采样器，Flux 的 `FluxGuidance` 也不适用于 SDXL。检查 CheckpointLoaderSimple 与 CLIPTextEncode 是否同一家族。

## 尺寸与数值

**size must be divisible by 8**

宽高必须是 8 的倍数（部分模型要求 16 或 64）。EmptyLatentImage 直接填 1024、1216 这类值；用 ImageScale 时选 `nearest-exact` 或 `lanczos`，并把 width / height 写死成合规值。

**图片全黑 / 全灰紫**

VAE 用错了。SD1.5 的图用 SDXL 的 VAE 解码就会发灰紫色；反之亦然。换回匹配的 VAE，或在 `VAELoader` 里显式加载对应 vae（如 `vae-ft-mse-840000`）。

**出图全是噪点**

denoise 填了 1.0 但输入是已有图像（图生图），或者 steps 太低（低于 10）。图生图把 denoise 调到 0.4-0.6，采样步数不低于 20。

## 加载与路径

**model not found / 下拉列表里没有模型**

文件没放对目录。检查点放 `models/checkpoints`，LoRA 放 `models/loras`，VAE 放 `models/vae`，ControlNet 放 `models/controlnet`，UNet 放 `models/unet`。放好后刷新页面（R 键）才会重新扫描。

**LoRA 加了没效果**

三个常见原因：总强度超过 1.5 导致画面崩坏反而看不出风格；LoRA 与底模家族不符（SDXL 的 LoRA 挂 SD1.5）；触发词没写进正向提示词。

**Custom node import failed**

第三方插件导入失败，通常是依赖缺失或版本不兼容。终端里会打印具体缺哪个模块，`pip install` 补上即可；官方内置节点不会触发这个错误。

## 流程控制

**队列卡住不结束 / 进度条不动**

大概率是某个节点在等一个永远不会来的输入（比如 `LoadImageMask` 选了个不存在的通道），或者批处理里混进了不同尺寸的图。先清空队列，再把 batch 拆成单张跑。

**两段式放大后画面变糊**

第二段的 denoise 太高。高清修复的二次采样一般用 0.4-0.5，超过 0.6 会重绘掉第一段的细节；放大倍率也别一步到位，1.5×2 比 4×1 稳。
