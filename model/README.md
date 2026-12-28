# 红岭中学 · 建筑外观 v0.15

[返回项目首页](../README.md) · [下载可编辑的 Blender 工程](scene/红岭中学-v0.15.blend) · [文字清单](inscriptions.json) · [提交反馈](https://github.com/sunjinghang2008/hongling-middle-school-cs2/issues)

这是一套独立于 CS2 地图的外观模型。场地、远景与建筑间距均为创作估计。外观参考红岭中学高中部，不提供实测资料或完整室内。模型为非官方作品。

![艺体中心与操场黄昏远景](../docs/images/dusk.jpg)

## 打开与查看

1. 用 Blender 4.5 LTS 打开 [红岭中学-v0.15.blend](scene/红岭中学-v0.15.blend)。文件自带材质和校徽贴图，文字已经转为网格。只看模型不必安装游戏、配置字体或运行脚本。
2. 按 F12 渲染默认的艺体中心外景。按小键盘 0 在相机与自由视图之间切换。实体模式不会显示完整的光照和贴图，可以切换到材质预览或渲染模式。
3. 在 Blender 文本编辑器里打开「读我 · 艺体中心与看台」查看全部 24 台相机的建议画幅。时间轴第 1 帧为夜景，第 2 帧为日景，第 3 帧为阴天柔光，第 4 帧为黄昏。

| 查看部位 | 相机 | 光照帧 | 渲染命令中的名称 |
| --- | --- | --- | --- |
| 艺体中心外梯 | A | 2 | `Steps` |
| 主席台与校徽 | C、U | 3 | `Stage`、`Crest` |
| 看台正面昼夜 | I | 3、1 | `Canopy`、`Lights` |
| 宿舍和食堂 | N、O | 3 | `Dorm`、`Dining` |
| 栖梧阁、双楼以及栏杆 | P、Q、R | 2 | `Qiwu`、`Towers`、`Rails` |
| 艺体中心石墙上的圆标 | V | 2 | `Plaque` |
| 看台横幅与连廊近景 | W、X | 3、2 | `Stand`、`BridgeText` |

## 模型图集

下面都是模型渲染。图片按原始构图缩小，点击可看大图。

| 弧形雨棚与桁架 | 屋顶球场的护网和斜撑 |
| --- | --- |
| ![雨棚](../docs/images/truss.jpg) | ![球场护网](../docs/images/mesh.jpg) |
| **看台日间** | **看台亮灯** |
| ![看台白天](../docs/images/day.jpg) | ![看台夜景](../docs/images/night.jpg) |
| **看台吊字与空白屏幕** | **主席台校徽** |
| ![正面看台](../docs/images/letters.jpg) | ![主席台校徽](../docs/images/crest.jpg) |
| **连廊横幅与缺字留空** | **博学楼的金属栏杆** |
| ![高处的两行横幅](../docs/images/banner.jpg) | ![连廊](../docs/images/rails.jpg) |
| **食堂窗带与架空层** | **小卖部门头** |
| ![宿舍下方食堂](../docs/images/dining.jpg) | ![小卖部](../docs/images/shop.jpg) |

## 从源码重建

使用 Blender 4.5 LTS，自带 Python 和 glTF 导入导出功能即可。在仓库根目录执行下列命令。若 Blender 没在 PATH 中，请换成可执行文件的完整路径。后台模式使用独立场景，已打开的 Blender 窗口不受影响。

文字建模默认读取 Windows 字体目录中的 `simkai.ttf`、`simhei.ttf`、`simsun.ttc` 和 `STXINGKA.TTF`。也可以设置环境变量 `HONGLING_FONTS` 指向本机已有的字体目录。楷体为必需字体，其余缺失时回退到楷体，字形会有差异。字体文件不在仓库内。

```shell
python tests/model_test.py
blender -b --factory-startup --python-exit-code 7 -P model/assemble.py -- publish
blender -b --factory-startup --python-exit-code 7 -P model/validate.py
```

`publish` 只在本地生成文件。所有结果都写入被 Git 忽略的 `model/build/`。重复运行会更新这个目录内的同名输出，手工改过的文件请另存。随附工程在 `model/scene/`，生成器只读。首次构建从随附工程读取校徽原图，核对 SHA-256 后离线使用。

- `红岭中学-v0.15.blend` 保留场景、相机、程序材质、植被与四种光照。
- `红岭中学-v0.15.glb` 包含建筑、场地、栏杆和日间基础材质，适合在支持 glTF 的工具中检查外观。远景、植被、完整灯光和程序材质保存在 Blender 工程里。
- `validate.py` 重开工程并独立导入 GLB，核对构件位置、相机、光照、横幅字序和字位间距、校徽原图及贴图坐标。另加 `-- bundled` 可用新生成的 GLB 和随附工程交叉核验。

### 渲染指定画面

先用第一条命令快速看两张草稿，第二条按原始画幅渲染，第三条生成全部 26 张高清图。三条命令可分别使用。

```shell
blender -b --factory-startup --python-exit-code 7 -P model/assemble.py -- draft Stage Stand
blender -b --factory-startup --python-exit-code 7 -P model/assemble.py -- hi Stand BridgeText
blender -b --factory-startup --python-exit-code 7 -P model/assemble.py -- hi all publish
```

## 修改位置

| 想改的内容 | 相关源文件 |
| --- | --- |
| 构建顺序、外部输入、导出 | [assemble.py](assemble.py)、[inputs.py](inputs.py)、[publish.py](publish.py) |
| 博学楼、栖梧阁与连廊 | [tower.py](tower.py)、[portico.py](portico.py)、[qiwu.py](qiwu.py)、[round.py](round.py)、[links.py](links.py) |
| 宿舍、食堂和小卖部 | [houses.py](houses.py)、[shop.py](shop.py) |
| 艺体中心与看台 | [center.py](center.py)、[roof15.py](roof15.py)、[tribune.py](tribune.py)、[canopy15.py](canopy15.py) |
| 校徽、标语和横幅 | [badge15.py](badge15.py)、[inscriptions.json](inscriptions.json) |
| 树木、日照、相机 | [grove.py](grove.py)、[light15.py](light15.py)、[shoot15.py](shoot15.py) |

## 文字和参考来源

[文字清单](inscriptions.json)中的空格代表保留的字位。实拍遮挡、模糊或画外的部分不补写，行首、行中、行尾的空格都参与排版。校徽直接使用原图，其余文字用近似的系统字体建模。欢迎在 Issue 中提供可公开核对的来源和对应字位。

- [艺体中心外墙、白钢架和屋顶球场](https://www.gooood.cn/new-sports-and-arts-centre-of-hongling-high-school-by-o-office-architects.htm)参考谷德设计网刊载的建筑摄影，摄影为吴嗣铭、张超。墙上小圆标在照片中不够清楚，模型暂用主席台校徽。其旁红字留空。
- [观众席与主席台近照](https://feng.ifeng.com/c/8xduwpTSQNa)参考凤凰网刊载的南都 N 视频报道，摄影为刘嘉琳。校徽上方的屏幕在模型中保持关闭。
- 看台吊字和横幅采用[红岭中学高中部官网正面照](https://hlzx.szftedu.cn/gzb_9121/xx_9122/xyxw_9128/202511/W020251104384395901888.jpg)，该照和上述近照来自不同届运动会。
- [栖梧阁及连廊](https://freewechat.com/a/MzU5NTIyNDgzNg%3D%3D/2247743941/1)依据福田教育刊载的照片分层核字。[宿舍楼名](https://www.sznews.com/news/content/2020-08/12/content_23444972.htm)和[校训](https://www.sznews.com/news/content/mb/2020-12/24/content_23836189.htm)另参照深圳新闻网公开报道。
- [校徽图源](https://zkzy-prod.oss-cn-shenzhen.aliyuncs.com/school/logo/71870a371ca3d08f91d945ea15693dd1.jpg)与[学校官网页眉](https://hlzx.szftedu.cn/images/hlzx2023_logo_pc.png)核对。工程中的两处校徽共用一张 640 × 640 像素的图案。

校徽、校名与所链接的摄影作品归相应权利人所有。仓库未收录原始参考照片、学生资料或个人文件。
