> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 禁用噪波（DisableNoise）

<div class="node-meta"><code>DisableNoise</code><span>model/sampling/noise</span><span>角色：噪声源</span><span class="star">★ 常用节点</span></div>

此节点提供一个空噪声配置，用于在采样过程中禁用噪声生成。它会输出一个不包含任何噪声数据的特殊噪声对象，因此任何连接到它的节点都会跳过与噪声相关的操作。此节点也可通过别名 “zero noise” 搜索到。

## 参数

该节点没有可调参数。

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| NOISE | NOISE | 噪声 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustomAdvanced / AddNoise
- **接线**：输出 NOISE 给 SamplerCustomAdvanced 的 `noise`；要复现结果就用固定种子的 RandomNoise。

## 使用案例

属于「噪声源」类节点，向下游提供噪声对象。它没有必填参数，接上端口即可生效。输出通常接 `SamplerCustomAdvanced`。输出类型是 NOISE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![DisableNoise 端口与连线示意](/svg/DisableNoise.svg)

## 同类节点

[添加噪波](/nodes/02/AddNoise.md) · [随机噪波](/nodes/02/RandomNoise.md)
