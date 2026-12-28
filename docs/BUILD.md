# 构建与编辑

此页用于构建 v0.8N 的本机漫游地图。v0.15 建筑外观请看[模型指南](../model/README.md)。游戏插件和地图的内部名称保留原值，旧版脚本、贴图及构建命令可以继续使用。

[返回首页](../README.md) · [提交改动](../CONTRIBUTING.md)

## 选择入口

| 目标 | 工具 | 说明 |
| --- | --- | --- |
| 检查或解压源图 | Python 3 | 不需要 CS2 |
| 跑脚本模拟测试 | Node.js | 不需要 Steam 登录，也无需安装 npm 包 |
| 编辑或完整编译 | Windows、CS2、CS2 Workshop Tools、Python 3 | 使用本机的 Hammer 和资源编译器 |

维护时使用 Python 3.14 和 Node.js 24 测试。请从仓库根目录运行命令。Windows 上如果 Python 命令是 `py`，可将下面的 `python` 换成 `py -3`。

## 首次构建

1. 在 Steam 安装 CS2 及其创意工坊工具，确认有 `game/bin/win64/resourcecompiler.exe`。先退出已有的 CS2 会话。
2. 选择同时含 `game` 和 `content` 的安装根目录。默认开发插件名为 `ridge_heights_dev`。如果同名插件已经存在，可以加 `--addon ridge_heights_lab`，后续命令都使用同一个名字。
3. 执行下面的命令。光照和可见性计算需要一段时间。每项编译日志保存在仓库的 `.build/<插件名>/` 下。

```powershell
$CS2 = 'C:\SteamLibrary\steamapps\common\Counter-Strike Global Offensive'
python tools/map_source.py verify
python tools/build.py --cs2-root "$CS2" --play
```

构建工具会从仓库的 `content` 和 `game` 目录读取输入，先校验地图，再在本机的两处 `csgo_addons` 下建立新插件。编译包含脚本、Panorama、材质、地图几何、碰撞、可见性和 4096 光照。仅需生成文件时省略 `--play`。

在 CS2 创意工坊工具中选择已构建的插件后，也可以从游戏控制台加载默认开发版本。

```text
map_workshop ridge_heights_dev ridge_heights_f
```

这里有三个不同用途的名称。

| 名称 | 用途 |
| --- | --- |
| `ridge_heights_n` | 仓库中 v0.8N 的源文件目录 |
| `ridge_heights_dev` | 默认的本地开发插件名，可换名以隔离版本 |
| `ridge_heights_f` | 源图、缩略图和雷达共用的资源名，沿用已有的内部引用 |

## 更新已构建的版本

修改仓库中的脚本或样式后，使用同一份工作树重新构建。已经运行过完整构建时，单改脚本、UI 或材质可以使用第一条命令。改过地图后使用第二条。

```powershell
python tools/build.py --cs2-root "$CS2" --update --assets-only
python tools/build.py --cs2-root "$CS2" --update
```

`--update` 会核对上次输出的路径和哈希。如果你在本机插件中进行了未导回的编辑，工具会在写入前停止。先把改动带回仓库，或用新插件名另建一份。不要提交 `.build` 目录。

## 编辑地图

源图位于 `content/csgo_addons/ridge_heights_n/maps/ridge_heights_f.vmap.gz`。它是完整 Hammer 源图的无损压缩件。旁边的 `.sha256` 校验解压后的原文件。

**直接在 Hammer 中编辑**　第一次可以先只准备插件，不启动完整烘焙。

```powershell
python tools/build.py --cs2-root "$CS2" --stage-only
$Map = Join-Path $CS2 'content\csgo_addons\ridge_heights_dev\maps\ridge_heights_f.vmap'
```

在 Hammer 打开上述地图并保存。退出编辑器后，执行下面的命令，把已编辑的源图打包回当前 Git 分支。再次编译前，请同时导回本机插件里改过的贴图、脚本或 UI 文件。

```powershell
python tools/map_source.py pack --input "$Map"
python tools/map_source.py verify
python tools/build.py --cs2-root "$CS2" --update
```

**仅查看源图**　执行 `python tools/map_source.py unpack` 可以在仓库的压缩文件旁还原 `.vmap`。它受 Git 忽略规则保护。还原命令会保留已有的不同文件。通过 `--output` 指定另一个文件名即可并存。构建始终读取已打包的源图，编辑后请先执行 `pack`。

地图改动应同时提交 `.vmap.gz` 和 `.vmap.sha256`。压缩文件无法逐行合并，编辑前建议在 Issue 中说明范围。

## 验证

```powershell
python tests/source_test.py
node tests/play_test.cjs
node tests/lift_test.cjs
```

还可以让测试对照本机安装的 API 声明和编译后的漫游脚本。下面的变量只对当前 PowerShell 会话生效。

```powershell
$env:CS2_POINT_SCRIPT = Join-Path $CS2 'content\csgo_addons\cs_script_demo\maps\scripts\point_script.d.ts'
$env:RIDGE_COMPILED_WALK = Join-Path $CS2 'game\csgo_addons\ridge_heights_dev\maps\scripts\ridge_walk.vjs_c'
node tests/play_test.cjs
node tests/lift_test.cjs
```

## 遇到问题

- **源图校验不通过**　检查压缩件和校验文件是否来自同一个提交。先保存你自己的改动，再从同一个版本补齐文件。
- **同名目录已存在**　首次使用新插件名，或从上次构建的工作树加 `--update`。工具不会接管陌生目录。
- **找不到资源编译器**　检查创意工坊工具是否安装，以及根目录是否误选成了 `game` 本身。
- **编译失败**　查看报错指出的单项日志。反馈时附上去除用户名、路径和账号信息的相关片段。
- **装备一开始显示默认外观**　等待游戏同步当前阵营的装备。地图不会给账号解锁额外外观。
