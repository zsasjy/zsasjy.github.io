> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Wan块置换（wanBlockSwap）

<div class="node-meta"><code>wanBlockSwap</code><span></span><span>角色：模型补丁</span></div>

此节点已弃用，不执行任何功能。它接受一个模型作为输入，并原样返回相同的模型。描述中的“NOP”表示它不执行任何操作。

## 参数

| 参数      | 类型           | 默认 / 范围 | 说明                                                       |
| ------- | ------------ | ------- | -------------------------------------------------------- |
| `model` | MODEL · 扩散模型 | —（连线输入） | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![wanBlockSwap 端口与连线示意](/svg/wanBlockSwap.svg)
