# 涂布测厚线

采集端 `thickness.capture.capture(values, drop=None)` 接受走料顺序的128个整数，返回一份可单独送往离线台的 `bytes`。夹具参数 `drop` 是FIFO漏去的零基格号，默认完整送达。现场复核台拿到的只有交件。

## TL交件

偏移0、1是十六进制54、4C。偏移2是实收点数，偏移3至14是原线锁存区。其后是每点两字节的小端无符号计数，顺序与FIFO实收顺序一致。点列后紧接一个状态字节，最高位为一次漏样标志，低七位为零。最后四字节是此前全部字节的CRC32，小端。锁存区为采集头和复核台共同使用的12字节原始记录，网关原样转交。

## 复核和切片单

同一 `thickness.station.Station()` 按线办理。`feed(part)` 输入一个字节片段，返回 `None`。每次 `end()` 表示一条线的外部线末，返回一张 Receipt，随后即可接办下一条。好件的 `status` 为 `OK`，`cells` 是按走料顺序的整数元组，`peak` 是首峰格号。坏件为 `BAD_LINE`、空元组和 `None`。独立读台命令 `python3 -B -m thickness.offline` 从标准输入读一条二进制交件，EOF 为线末，标准输出为包含这三个字段的 JSON。

## 运行

在根目录执行 `python3 -m thickness.demo` 可看到同台退掉一条短件、再按原序交回一条漏样好线。切片单中的 `0*124` 表示连续124个零。`python3 -B -m thickness.incident` 依次办理两条事故线，结果偏离时以非零状态退出。`python3 -B -m unittest discover -v` 核对全部业务回归。根目录 `.pointwise-runtime.json` 登记实际演示和全套验证入口。本工程仅使用 Python 标准库。
