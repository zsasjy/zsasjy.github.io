> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanAnimate2Cache（WanAnimate2Cache）

<div class="node-meta"><code>WanAnimate2Cache</code><span>model/conditioning/wan/animate</span><span>角色：模型补丁</span></div>

该节点会预先缓存姿态视频各数据块的激活值，这样就不必在每个采样步骤中重新计算，生成时间大约可以减半。代价是额外内存占用：在 480x832 分辨率、81 帧、bf16 精度下约需 12.5 GB 系统内存，且随分辨率和视频长度增长。

## 参数

| 参数       | 类型           | 默认 / 范围           | 说明                                                                                    |
| -------- | ------------ | ----------------- | ------------------------------------------------------------------------------------- |
| `model`  | MODEL · 扩散模型 | —（连线输入）           | 附加了姿态视频激活缓存的克隆模型。生成完成后缓存会自动释放。                                                        |
| `device` | COMBO        | cpu、gpu           | 缓存的存放位置。cpu（内存）是安全选择；在常规尺寸下，缓存与模型无法同时放入显存。gpu（显存）如果放得下则可能更快。（默认值："cpu"）               |
| `dtype`  | COMBO        | default、int8、int4 | 存储精度。default 以模型的计算 dtype 存储激活值。int8 将缓存减半，int4 减至四分之一，convrot 用于保持精度。（默认值："default"） |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`device`（cpu）、`dtype`（default） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![WanAnimate2Cache 端口与连线示意](/svg/WanAnimate2Cache.svg)

## 同类节点

[WanAnimate2ToVideo](/nodes/03/WanAnimate2ToVideo.md) · [Wan动画转视频](/nodes/03/WanAnimateToVideo.md)
