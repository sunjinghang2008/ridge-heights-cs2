# 岭上课间 · Ridge Heights

一座可以慢慢逛的虚构校园。沿着跑道看台走一圈，坐电梯到高处看看连廊和山景，也可以切换飞行视角检查建筑、树木和日照。

**CS2 本地单人地图** · **v0.8N** · [English](docs/README.en.md) · [构建与编辑](docs/BUILD.md) · [参与开发](CONTRIBUTING.md) · [反馈问题](https://github.com/sunjinghang2008/ridge-heights-cs2/issues/new/choose)

![项目美术预览，跑道、看台、连廊和山景](content/csgo_addons/ridge_heights_n/panorama/images/map_icons/screenshots/1080p/ridge_heights_f.png)

*项目美术预览。游戏内的光照和材质会随本机渲染设置变化。*

## 先体验什么

- **步行和电梯**　两部电梯服务 17 层，一部服务 13 层。靠近呼梯按钮按 E，在轿厢内对准楼层按钮按 E。
- **自由飞行**　按 Shift + R 切换。飞行时不会触发呼梯或挡门，退出时会寻找可站立的位置。
- **道具反馈**　按 B 使用本局虚拟余额购买，按 4 循环选择。六种投掷道具使用 CS2 自带的运动、碰撞和音画效果。投出后自动补回同类道具，主动切换装备时不强制切回。背包满时等待空位。

进图自动加入 T 方。角色伤害关闭，枪械弹药保持为零。地图会读取当前阵营已装备的刀，装备信息同步稍慢时可能短暂显示默认刀。

> **感官提示**　道具可能产生强光、火焰和突然的响声。直接步行或飞行即可体验整张地图。

## 在本机运行

准备 Windows、Steam 中的 CS2 与创意工坊工具，以及 Python 3。打开 PowerShell，在克隆后的仓库根目录执行以下命令。把示例路径换为你的 CS2 安装目录，该目录下应有 `content` 和 `game`。

```powershell
$CS2 = 'C:\SteamLibrary\steamapps\common\Counter-Strike Global Offensive'
python tools/map_source.py verify
python tools/build.py --cs2-root "$CS2" --play
```

首次构建会创建独立插件 `ridge_heights_dev`，校验并还原完整源图，然后编译材质、脚本、碰撞、可见性和光照。启动前请先退出已有 CS2 会话。已有同名插件时，使用 [构建指南](docs/BUILD.md) 中的更新或换名选项。

## 不装游戏也能参与

地图还原工具只用 Python 标准库。两组游戏脚本测试使用 Node.js 内置模块，不需要账号或第三方包。

```shell
python tests/source_test.py
node tests/play_test.cjs
node tests/lift_test.cjs
```

| 想改的内容 | 从这里开始 |
| --- | --- |
| 建筑、空间、灯光 | [Hammer 源图](content/csgo_addons/ridge_heights_n/maps) 和 [还原方法](docs/BUILD.md#编辑地图) |
| 玻璃、植被、天空和反射 | [材料与纹理](content/csgo_addons/ridge_heights_n/materials) |
| 出生、装备与道具归还 | [ridge_walk.js](content/csgo_addons/ridge_heights_n/maps/scripts/ridge_walk.js) |
| 电梯、门和楼层 | [ridge_lift.js](content/csgo_addons/ridge_heights_n/maps/scripts/ridge_lift.js) |
| 归还提示 | [界面布局](content/csgo_addons/ridge_heights_n/panorama/layout/custom_game/ridge_echo.xml) 和 [样式](content/csgo_addons/ridge_heights_n/panorama/styles/custom_game/ridge_echo.css) |

欢迎提交 [Issue](https://github.com/sunjinghang2008/ridge-heights-cs2/issues) 或 [Pull Request](https://github.com/sunjinghang2008/ridge-heights-cs2/pulls)。可以从材质在不同光照下的表现、界面可读性、低配置表现和电梯边界条件入手。详情见 [贡献指南](CONTRIBUTING.md) 和 [版本记录](CHANGELOG.md)。

校园为虚构场景。仓库提供可编辑源文件和构建工具，CS2 及其引擎资源由本机游戏提供。
