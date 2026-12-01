> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LoopProgress（LoopProgress）

<div class="node-meta"><code>LoopProgress</code><span>sd</span><span>角色：输出落盘</span></div>

LoopProgress 是一个仅用于开发的辅助节点，用于向 ComfyUI 服务器界面报告循环进度。每次执行时，它会向客户端发送文本 "Iteration X / Y"，并原样返回当前迭代位置，因此它可以内联放置在循环中，而不会改变数据流。

## 参数

| 参数         | 类型     | 默认 / 范围 | 说明                                                  |
| ---------- | ------ | ------- | --------------------------------------------------- |
| `start_id` | STRING | 文本      | 进度消息所属的提示词/循环实例的标识符。传入列表中的第一个项用于将进度文本路由到正确的运行中执行实例。 |
| `position` | INT    | 整数      | 当前迭代位置，从 `position` 输入原样传递。                         |
| `total`    | INT    | 整数      | 迭代总次数。与 `position` 一起用于构建 "Iteration X / Y" 进度消息。   |

## 输出

| 输出  | 类型  | 说明 |
| --- | --- | -- |
| INT | INT | 整数 |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `INT` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

从 `start_id`（文本）、`position`（整数）、`total`（整数） 开始填就能跑起来。典型上游是 `VAEDecode`。输出类型是 INT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoopProgress 端口与连线示意](/svg/LoopProgress.svg)

## 同类节点

[LoopIteration](/nodes/10/LoopIteration.md) · [LoopResult](/nodes/10/LoopResult.md)
