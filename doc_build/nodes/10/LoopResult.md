> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LoopResult（LoopResult）

<div class="node-meta"><code>LoopResult</code><span>sd</span><span>角色：输出落盘</span></div>

LoopResult 是仅面向开发者的输出节点，用于标记循环块的结束点。它按顺序收集传入的值（命名为 `output0`、`output1` 等），并释放由关闭 ID 标识的外部执行块。由于输入指纹始终返回 NaN，该节点会被视为始终已更改，并在每次运行时重新执行。

## 参数

| 参数         | 类型     | 默认 / 范围 | 说明                      |
| ---------- | ------ | ------- | ----------------------- |
| `close_id` | STRING | 文本      | 要关闭的循环块的标识符；仅使用列表中的第一个值 |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「LoopResult」是链路末端节点，本身不再向下游输出。从 `close_id`（文本） 开始填就能跑起来。典型上游是 `VAEDecode`。

## 端口与连线示意

![LoopResult 端口与连线示意](/svg/LoopResult.svg)

## 同类节点

[LoopIteration](/nodes/10/LoopIteration.md) · [LoopProgress](/nodes/10/LoopProgress.md)
