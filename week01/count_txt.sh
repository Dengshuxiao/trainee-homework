#!/bin/bash

# 统计当前文件夹里的 .txt 文件数量
count=$(find . -maxdepth 1 -type f -name "*.txt" | wc -l)

# 输出结果
echo "week01 文件夹中的 .txt 文件数量为：$count"
