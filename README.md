# Charybdis 4×6 · ZMK Vial

[English](README.en.md) · [固件构建](https://github.com/tangbonze/zmk-config-charybdis/actions?query=branch%3Azmk-vial)

此分支与 [Keyball61 的 zmk-vial 分支](https://github.com/tangbonze/zmk-config-Keyball61/tree/zmk-vial) 同样使用上游 ZMK `v0.3`、[zmk-vial](https://github.com/tangbonze/zmk-vial) 和 [PMW3610 驱动](https://github.com/tangbonze/zmk-pmw3610-driver)。保留 56 键、右手主控、PMW3610 接线和现有键位。左右两半的深度休眠超时均为 15 分钟。

## 刷机和连接

从构建产物中下载固件。右手刷 `charybdis_right`，左手刷 `charybdis_left`。从其他分支迁移时建议左右半都刷此分支的固件。`settings_reset` 会清除配对和已保存设置，仅在需要清除设置时使用。

- **USB** · 用数据线连接右手，通过原版 Vial 桌面端或兼容 WebHID 的 Vial Web 改键。
- **蓝牙** · 先将键盘与电脑配对，再用 [Vial+ 桌面端](https://github.com/tangbonze/vial-gui/releases/latest)或 [Vial+ Web](https://tangbonze.github.io/vial-web/)连接。网页需要浏览器支持 Web Bluetooth。
- **矩阵测试** · 在 Vial 的 Matrix tester 中点 Unlock，按住左手最上排前两颗键的物理位置，依次检查两半的开关。

## 轨迹球

右手 PMW3610 的传感器基准为 800 CPI。Vial 的 **Layout** 页可以调节指针倍率、滚动速度、轴反转和互换，并选择 Auto-Mouse、Scroll 和 Snipe 对应的层。预设为 Mouse 层 3、Scroll 层 4、Snipe 层 5，默认 Snipe 速度为 50%。

需要绑定滚动、Snipe、CPI 加减等动作时，在 Vial 的 **Keymap → User** 选择相应的 `TB_*` 键值。预设保存到键盘，两种连接方式读取同一份配置。

## 重新生成 Vial 布局

修改矩阵变换或物理坐标后，使用 west 工作区内的 `zmk-vial` 模块重新生成定义。

```sh
python3 tools/generate-vial-layout.py /path/to/zmk-vial
```

原有 DYA 固件及说明见 [main 分支](https://github.com/tangbonze/zmk-config-charybdis/tree/main)。
