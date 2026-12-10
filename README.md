# dropbear_ssh

基于apatch/magisk/kernelsu的SSH模块。

目前可以在后台保活，20秒监控一次，防止程序关闭。

### 打包
```
npm run build

zip -r openssh-module.zip -x "*.DS_Store" -x ".git/*" -x ".idea/*" && adb push frpc-module.zip /sdcard/
```
#### 更新ssh服务

这里下载之后解压替换`system/bin/`相关文件。

https://github.com/eyun-tv/dropbear-android/tree/master/target/aarch64-linux-android
#### 欢迎微信关注 👉 小白技术社