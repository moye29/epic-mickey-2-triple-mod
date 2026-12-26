# Disney Epic Mickey 2 三合一补丁（汉化 + 60 FPS + 本地双人）

Steam 版《Disney Epic Mickey 2: The Power of Two》三件套合并补丁：

- **简体中文**：newbility 的汉化
- **60 FPS**：Roskud 的帧率解锁
- **本地双人分屏**：Playforward 的 em2coop（原 PC 版被砍掉的双人模式，奥斯华可由 2P 手柄控制）

三者原本互斥：汉化和 60 FPS 都校验原版 exe、双人 DLL 只认原版 exe 的哈希、汉化和双人又都改了同一个 `UIhud.pak`。这个包做的事：

- 把汉化与双人的 HUD 改动在成员/标签级别合并成一个 `UIhud.pak`（补丁形式生成，不含游戏原文件，见下）
- 把双人 DLL 内置的 exe 哈希校验改指 60 FPS 版 exe，使双人能在 60 FPS 下工作

**已实测**（2026-12-26）：Windows 与 Steam Deck 均可同时出现中文、59–60 FPS、分屏双人。

## 前置（按顺序装）

需要正版游戏（Steam App 245300），游戏语言设为英语。

1. 汉化：<https://github.com/newbility/Disney_Epic_Mickey_2_CN>（按它的说明装；它会校验原版 exe，所以必须在 60 FPS 之前）
2. 60 FPS：<https://github.com/Roskud/epic-mickey-2-60fps-unlock>（Windows 用它的 Windows 包，Deck 用它的 SteamDeck 包或手动文件包）

## 安装三合一

需要 Python 3（Steam Deck 自带；Windows 没有就装一个）。

- Windows：双击 `install_windows.bat`，把游戏文件夹拖进去回车
- Steam Deck（桌面模式）：终端里 `./install_deck.sh`（游戏装在 SD 卡就把游戏文件夹路径跟在后面）
- 或者直接：`python3 install.py <游戏文件夹>`

安装器会逐个校验文件哈希，不符合就停下说明原因，不会乱改；改动前的文件都备份在游戏文件夹的 `TripleMod_backup/` 里。装完不要再跑汉化/双人的安装器，也不要用 Steam「验证完整性」，那会把文件打回原版。

`UIhud.pak` 的合并是补丁式的：包里只带被改动的两个成员数据，安装器用你自己的正版 `UIhud.pak`（原版或汉化版均可）现场重建，并校验成品哈希。本仓库不含任何迪士尼游戏原文件（exe / pak 本体都不在内）。

## 双人怎么玩

- 一台机器、两个手柄，竖版分屏。奥斯华在场时（普通 3D 区域），2P 手柄按 Start 加入；再按一次 Start 退出，奥斯华回到 AI 控制
- 只有一个手柄时它默认绑给 1P，Start 会被忽略——键盘 + 一个手柄不行；可以 1P 用键鼠、2P 用手柄（需要第二个输入设备占住 1P 的手柄位时按说明试）
- 已知问题（原双人 mod 的特性）：某些固定 2D 视角的放映机关卡，奥斯华侧视角不正常、操作别扭；2P 按 Start 关掉分屏再重开可缓解，这类段落建议单人过

## Steam Deck 备注

- 分辨率建议改成 1280×720：游戏画面按 16:9 设计，在 1280×800（16:10）下填满屏幕会裁掉左右边缘，贴角的 HUD（比如右上角奥斯华的头像）会显示不全；改成 720 后 HUD 完整，代价是上下有黑边。改法是把下面这个文件里的 `WindowWidth` 改 1280、`WindowHeight` 改 720（全屏下游戏自动生成的是 800，要手动改这一次）：`steamapps/compatdata/245300/pfx/drive_c/users/steamuser/AppData/Roaming/Disney Interactive Studios/Epic Mickey 2/AppSettings.ini` 里的 `WindowWidth` / `WindowHeight`
- 「额外内容 → 影片」的短片字幕是汉化作者的外挂字幕程序，靠 Windows 窗口叠加，Deck/Proton 下用不了；主线剧情字幕在游戏文件内，不受影响

## 卸载

把 `TripleMod_backup/` 里的文件按原路径拷回去，或用 Steam 验证完整性后按「前置」顺序重装汉化与 60 FPS。

## 出处与许可

- 汉化 by newbility：<https://github.com/newbility/Disney_Epic_Mickey_2_CN>，译文与字体部分遵循 **CC BY-NC-SA 4.0**（署名、非商业、相同方式共享）；字体 Source Han Sans SC 遵循 SIL OFL 1.1
- 60 FPS 解锁 by Roskud：<https://github.com/Roskud/epic-mickey-2-60fps-unlock>，MIT
- 本地双人 by Playforward：<https://github.com/Playforward/em2coop>，MIT（本包内 `binkw32.dll` 是其预编译 DLL 的改哈希版本，`tools/apply_vcdiff.py` 与 InputMappings 增量来自该项目，许可证全文见 `LICENSE-em2coop-MIT.txt`）
- 本包的合并脚本与说明：MIT

非官方粉丝补丁，与 Disney 无关。需要正版游戏才能使用。
