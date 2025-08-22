#!/bin/bash

# 最简洁版本：只输出有效的sf命令信息
OUTPUT_FILE="${1:-sf_programs_with_params.txt}"
> "$OUTPUT_FILE"

# 查找sf命令
SF_COMMANDS=$(find $(echo $PATH | tr ':' ' ') -name "sf*" -type f -executable 2>/dev/null | xargs -I {} basename {} | sort -u)

echo "找到 $(echo "$SF_COMMANDS" | wc -w) 个sf命令"
echo "开始处理..."

# 计数器
count=0

# 黑名单：会卡住或有问题的命令
BLACKLIST="sfhandvel2rsf"

# 处理命令
for cmd in $SF_COMMANDS; do
    count=$((count + 1))
    echo "[$count] 正在处理: $cmd"
    
    # 检查黑名单
    if echo "$BLACKLIST" | grep -q "\b$cmd\b"; then
        echo "  - 在黑名单中，跳过"
        continue
    fi
    
    if command -v "$cmd" >/dev/null 2>&1; then
        # 使用最简单可靠的方法，不使用stdin重定向
        output=$(timeout 2s "$cmd" 2>&1 || true)
        
        # 只保留包含标准帮助格式的输出
        if echo "$output" | grep -q "^NAME\|^DESCRIPTION\|^SYNOPSIS"; then
            if ! echo "$output" | grep -qi "not installed\|reinstall\|missing packages\|segmentation fault\|parse_except\|Error:"; then
                # 更宽松的条件：包含PARAMETERS或者包含参数描述
                has_params=false
                if echo "$output" | grep -q "^PARAMETERS"; then
                    has_params=true
                elif echo "$output" | grep -qE "^\s+[a-zA-Z_]+=.*\s"; then
                    # 检查是否有参数格式的行（如：dt= time sampling interval）
                    has_params=true
                fi
                
                if [ "$has_params" = true ]; then
                    filtered_output=$(echo "$output" | awk '
                        /^USED IN/ { exit }
                        /^SOURCE/ { exit }
                        /^VERSION/ { exit }
                        /^COMMENTS/ { next }
                        { print }
                    ')
                    echo "$filtered_output" >> "$OUTPUT_FILE"
                    echo "" >> "$OUTPUT_FILE"
                    echo "  - 已保存（包含参数信息）"
                else
                    echo "  - 没有参数信息，跳过"
                fi
            else
                echo "  - 跳过错误输出"
            fi
        else
            echo "  - 非标准格式，跳过"
        fi
    else
        echo "  - 命令不可执行"
    fi
done

echo "处理完成！共处理 $count 个命令"