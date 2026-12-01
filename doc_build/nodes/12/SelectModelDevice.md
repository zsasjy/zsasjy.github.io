> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 选择模型设备（SelectModelDevice）

<div class="node-meta"><code>SelectModelDevice</code><span>advanced/multigpu</span><span>角色：模型补丁</span></div>

`Select Model Device` 节点允许你手动选择扩散模型在哪个设备（CPU 或特定 GPU）上运行。它可以将模型移动到其他设备，并自动处理与其他多 GPU 节点的冲突。选择 `"default"` 会恢复模型加载器最初选择的设备。

## 参数

| 参数       | 类型           | 默认 / 范围     | 说明                                            |
| -------- | ------------ | ----------- | --------------------------------------------- |
| `model`  | MODEL · 扩散模型 | —（连线输入）     | 扩散模型，现在放置在所选设备上。如果设备无效或不可用，则模型会原样传递。          |
| `device` | COMBO        | default、cpu | 模型的目标设备。选项会根据当前机器上可用的设备动态生成。（默认值：`"default"`） |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`device`（default、cpu） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SelectModelDevice 端口与连线示意](/svg/SelectModelDevice.svg)

## 同类节点

[多GPU CFG 拆分](/nodes/12/MultiGPU_WorkUnits.md) · [选择 CLIP 设备](/nodes/12/SelectCLIPDevice.md) · [选择VAE设备](/nodes/12/SelectVAEDevice.md)
