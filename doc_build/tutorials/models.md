> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型体系与存放

「模型放进去了但节点里选不到」是 ComfyUI 新用户第一高频问题，原因几乎都在这两件事上：**放错子目录**，或者**没刷新生效**。

## 各类模型放哪

全部模型都在 ComfyUI 目录下的 `models/` 里，按类型分文件夹，**不能混放**：

| 模型类型             | 目录                                                  | 典型文件                     | 谁在用                    |
| ---------------- | --------------------------------------------------- | ------------------------ | ---------------------- |
| 大模型 / checkpoint | `models/checkpoints`                                | `.safetensors` 2\~7GB    | CheckpointLoaderSimple |
| 扩散模型（分离式）        | `models/diffusion_models`                           | `.safetensors`           | UNETLoader             |
| 文本编码器            | `models/text_encoders`                              | `.safetensors`           | CLIPLoader             |
| VAE              | `models/vae`                                        | `.safetensors` / `.pt`   | VAELoader              |
| LoRA             | `models/loras`                                      | `.safetensors` 几十\~几百 MB | LoraLoader             |
| CLIP Vision      | `models/clip_vision`                                | `.safetensors`           | CLIPVisionLoader       |
| ControlNet       | `models/controlnet`                                 | `.safetensors`           | ControlNetLoader       |
| 放大模型             | `models/upscale_models`                             | `.pth` / `.safetensors`  | UpscaleModelLoader     |
| Embedding / 文本反转 | `models/embeddings`                                 | `.pt` / `.safetensors`   | 在提示词里引用，无节点            |
| 超分 / 面部修复        | `models/upscale_models`、`models/facerestore_models` | —                        | 对应加载节点                 |
| 风格模型 / Hyper 等   | `models/loras`                                      | —                        | 当 LoRA 用               |

几条容易搞错的：

- **`models/unet` 和 `models/diffusion_models` 不是一回事**，新版用后者，老工作流里出现的 unet 路径也还能读。Flux 这类分离式模型必须拆成 diffusion_models + text_encoders + vae 三份分别放。
- **Embedding 没有加载节点**，放到 `models/embeddings` 后，在提示词里写 `embedding:文件名` 就能生效（部分版本支持 `(embedding:名字:1.2)` 加权）。
- **放大模型和放大节点不是一回事**：`UpscaleModelLoader` 加载的是 ESRGAN 这类模型文件，`ImageScale` 只是像素插值，不需要模型。

## 放完为什么不生效

模型列表是 ComfyUI 启动时扫描目录生成的，放新文件后必须让它重新扫：

1. 画布上按 **`R`** 刷新节点定义 —— 大多数情况这样就行
2. `R` 无效就重启进程
3. 还是不显示，去左侧「模型库」（`M`）看那个目录是否为空 —— 空的话就是路径不对，不是缓存问题

## 文件命名

同一目录下重名文件会冲突，模型下拉框里显示的是**相对路径**，所以可以建子文件夹分类：

```
models/checkpoints/
├── sd15/
│   └── realisticVision_v60.safetensors
└── sdxl/
    └── juggernautXL_v9.safetensors
```

下拉框里会显示成 `sd15/realisticVision_v60.safetensors`，一眼知道是哪个底模，别用 `model1`、`final_final` 这种名字。

## 和别人共用模型（A1111 / WebUI）

同时装了 WebUI 的话，没必要把几 GB 的模型复制两份。在 ComfyUI 目录建 `extra_model_paths.yaml`（同目录有 `extra_model_paths.yaml.example` 可以照抄改）：

```yaml
a1111:
    base_path: /path/to/stable-diffusion-webui/
    checkpoints: models/Stable-diffusion/
    loras: models/Lora/
    vae: models/VAE/
    embeddings: embeddings/
    controlnet: models/ControlNet/
```

几条规则：

- 顶层 `a1111` 只是配置名，随便起，起多个配置就会同时扫描多个来源
- `base_path` 是基准路径，下面的键填**相对 `base_path`** 的路径
- 路径写错不会报错，只是扫不到 —— 改完必须重启，`extra_model_paths.yaml` 不支持热更新
- 想追加 ComfyUI 自己的路径也能写，比如再加一段 `comfyui: base_path: ...`，两边都生效

Windows 路径用正斜杠或者双反斜杠，别用单个 `\`，YAML 里会被当转义。

## 模型从哪来

优先用官方渠道和模型作者发布的原始仓库。下载 `.safetensors` 格式，`.ckpt` 能不用就不用（它内部是 pickle，有执行代码的风险）。

看到 `vae`、`clip`、`text_encoder` 单独的文件，说明这个模型是分离式的，要按它要求的目录各放一份，不能只丢 checkpoint 就以为装好了。工作流作者通常会写清楚需要哪些文件。

## 显存和模型大小

粗略参考，实际看具体模型：

| 模型规模        | 显存需求（fp16） | 说明             |
| ----------- | ---------- | -------------- |
| SD1.5 类     | 4\~6 GB    | 入门最友好          |
| SDXL 类      | 8\~12 GB   | 1024 分辨率       |
| Flux / 大参数量 | 12 GB 起    | 常需要 fp8 量化版才能跑 |

跑不动时优先换量化版本（fp8），比降分辨率带来的画质损失小得多。

## 下一步

模型齐了，去 [提示词写法](/tutorials/prompt.md) 让它按你的意思画。
