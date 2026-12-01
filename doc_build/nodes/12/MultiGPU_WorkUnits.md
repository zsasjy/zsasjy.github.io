> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 多GPU CFG 拆分（MultiGPU_WorkUnits）

<div class="node-meta"><code>MultiGPU_WorkUnits</code><span>advanced/multigpu</span><span>角色：模型补丁</span></div>

MultiGPU CFG Split 节点可以让同一台电脑中的多张 GPU 一起参与扩散采样。实际提速会因工作流而不同，但在常见工作流中，已经测到最高约 1.95 倍的加速效果。 不支持混用不同型号的 GPU，已安装的 GPU 必须是同类型，例如 2 张 5090，或 2 张 5080。 ComfyUI 在启动时会自动检测系统中已安装的多张 GPU。 任何使用 Ampere 及以上架构、并且由两张相同 GPU 组成的配置都可以，例如 2 x 3090 或 2 x RTX6000 Pro。 \* LTX-2.3 \* WAN 2.2 \* FLUX.2 Klein - Base Versions \* Z-Image \* Stable Diffusion 3.5 Large \* Hunyuan Video \* Qwen-Image-Edit-2511 \* Hunyuan-3D-v2.1 \* SDXL

## 参数

| 参数         | 类型           | 默认 / 范围 | 说明                                             |
| ---------- | ------------ | ------- | ---------------------------------------------- |
| `model`    | MODEL · 扩散模型 | —（连线输入） | 已为 MultiGPU CFG 拆分准备好的模型，可直接用于加速采样。            |
| `max_gpus` | INT          | ≥ 1     | 允许用于拆分负载的相同 GPU 的最大数量。通常设为系统中已安装且型号一致的 GPU 数量。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`max_gpus`（2） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MultiGPU_WorkUnits 端口与连线示意](/svg/MultiGPU_WorkUnits.svg)

## 同类节点

[选择 CLIP 设备](/nodes/12/SelectCLIPDevice.md) · [选择模型设备](/nodes/12/SelectModelDevice.md) · [选择VAE设备](/nodes/12/SelectVAEDevice.md)
