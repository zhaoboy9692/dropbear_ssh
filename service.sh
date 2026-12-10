#!/system/bin/sh

# 1. 强化等待逻辑：不仅等系统启动，还要等网络接口出现
until [ "$(getprop sys.boot_completed)" -eq 1 ]; do
  sleep 5
done

# 额外等待 10 秒，确保 Android 内部网络服务完全就绪
sleep 30

# 2. 环境配置
TERMUX_BASE="/data/data/com.termux"
TERMUX_USER=$(ls -ld "$TERMUX_BASE" | awk '{print $3}')
TERMUX_BIN="$TERMUX_BASE/files/usr/bin"
LOG_FILE="/data/local/tmp/ssh_service.log"
su $TERMUX_USER -s /data/data/com.termux/files/usr/bin/sh -c "LD_LIBRARY_PATH=/data/data/com.termux/files/usr/lib PATH=/data/data/com.termux/files/usr/bin /data/data/com.termux/files/usr/bin/sshd -p 2222 -o 'ListenAddress 0.0.0.0' "
if [ $? -eq 0 ]; then
    echo "[$(date)] 自启动成功！" >> $LOG_FILE
else
    echo "[$(date)] 自启动依然失败，可能是权限或配置问题。" >> $LOG_FILE
fi