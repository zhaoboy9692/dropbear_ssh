#!/system/bin/sh

# ========================================================
# 脚本名称: Termux OpenSSH Magisk 自启脚本
# 功能: 自动识别 Termux 环境，确保安装 openssh 并启动服务
# 端口: 2222 (可自行修改)
# ========================================================

# 1. 定义基础路径
TERMUX_BASE_DIR="/data/data/com.termux"
LOG_FILE="/data/local/tmp/ssh_service.log"
su u0_a337 -s /data/data/com.termux/files/usr/bin/sh -c "LD_LIBRARY_PATH=/data/data/com.termux/files/usr/lib PATH=/data/data/com.termux/files/usr/bin /data/data/com.termux/files/usr/bin/sshd -p 2222 -o 'ListenAddress 0.0.0.0' -D"
# 2. 检查 Termux 是否安装，没安装则退出
if [ ! -d "$TERMUX_BASE_DIR" ]; then
    echo "[$(date)] 错误: 未检测到 Termux 目录，脚本终止。" > $LOG_FILE
    exit 1
fi