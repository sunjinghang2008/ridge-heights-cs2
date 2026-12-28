# 红岭中学

以红岭中学高中部的建筑外观为参考，制作虚构校园的三维模型和 CS2 单人漫游。个人非官方项目，与学校无隶属关系。

[打开模型说明](model/README.md) · [下载 Blender 工程](model/scene/红岭中学-v0.15.blend) · [CS2 构建指南](docs/BUILD.md) · [参与开发](CONTRIBUTING.md) · [反馈问题](https://github.com/sunjinghang2008/hongling-middle-school-cs2/issues/new/choose) · [English](docs/README.en.md)

![红岭中学外观模型，沿跑道望向看台和红白宿舍](docs/images/stands.jpg)

| 版本 | 当前内容 | 怎么看 |
| --- | --- | --- |
| **v0.15 建筑外观** | 博学楼、栖梧阁、四条连廊、宿舍食堂、艺体中心和看台 | 下载上面的工程，用 Blender 4.5 LTS 打开。可以直接按 F12 渲染 |
| **v0.8N 本机漫游** | CS2 单人地图、三部电梯、自由飞行和道具反馈 | 参照下方指引构建。v0.15 的建筑尚未导入此地图 |

## v0.15 建筑外观

| 艺体中心外梯与石笼墙 | 主席台校徽与前沿栏杆 |
| --- | --- |
| ![外梯、球场和石笼墙](docs/images/arts.jpg) | ![息屏和主席台栏杆](docs/images/stage.jpg) |
| **博学楼与栖梧阁** | **红白墙砖和晾台** |
| ![双楼及四条连廊](docs/images/towers.jpg) | ![宿舍栏杆与空调机位](docs/images/dorm.jpg) |

上图均为模型渲染。工程含 24 台相机和四种光照。建筑尺寸、间距与机位按照片估计，场景没有实测数据或完整室内。校徽上方屏幕保持关闭。横幅只录入实拍上可以辨认的字，缺字留空。更多图见[模型图集和参考来源](model/README.md)。

## v0.8N 本机漫游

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
python tests/model_test.py
python tests/source_test.py
node tests/play_test.cjs
node tests/lift_test.cjs
```

| 想改的内容 | 从这里开始 |
| --- | --- |
| 独立建筑模型、外观和文字 | [建模源码](model/) 和 [文字清单](model/inscriptions.json) |
| CS2 建筑、空间、灯光 | [Hammer 源图](content/csgo_addons/ridge_heights_n/maps) 和 [还原方法](docs/BUILD.md#编辑地图) |
| 玻璃、植被、天空和反射 | [材料与纹理](content/csgo_addons/ridge_heights_n/materials) |
| 出生、装备与道具归还 | [ridge_walk.js](content/csgo_addons/ridge_heights_n/maps/scripts/ridge_walk.js) |
| 电梯、门和楼层 | [ridge_lift.js](content/csgo_addons/ridge_heights_n/maps/scripts/ridge_lift.js) |
| 归还提示 | [界面布局](content/csgo_addons/ridge_heights_n/panorama/layout/custom_game/ridge_echo.xml) 和 [样式](content/csgo_addons/ridge_heights_n/panorama/styles/custom_game/ridge_echo.css) |

欢迎提交 [Issue](https://github.com/sunjinghang2008/hongling-middle-school-cs2/issues) 或 [Pull Request](https://github.com/sunjinghang2008/hongling-middle-school-cs2/pulls)。可以从材质在不同光照下的表现、界面可读性、低配置表现和电梯边界条件入手。详情见 [贡献指南](CONTRIBUTING.md) 和 [版本记录](CHANGELOG.md)。

CS2 及其引擎资源由本机游戏提供。校名和校徽归相应权利人所有。个人素材和用于比照的实拍照片不随仓库提供。
