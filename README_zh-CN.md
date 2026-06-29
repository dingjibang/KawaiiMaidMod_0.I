![LOGO](utils/intro.png)
## kawaiimaidmod / kawaiimaidmod+ for CDDA 0.I stable
从最后版本的`KawaiiMaidMod v2.7.4 231106`升级，并可以在[CDDA 0.I 稳定版本](https://github.com/CleverRaven/Cataclysm-DDA/releases/tag/0.I)使用。

## 介绍
- 这是一个来自日本的CDDA Mod，包含一些可爱的服饰和酷炫的武器，如女仆装、水手服、死库水、婚纱等（？）内容，可以让你或你的伙伴打扮起来嘿嘿嘿。
- 原版在2020年停止更新，已经不兼容最新的CDDA Mod格式，我进行了一定的移植。
- 添加了`中文`、`英文`翻译，`原版日文`仍然保留。

## 如何使用
- 点击下方选择你的语言，将`KawaiiMaidMod`和`KawaiiMaidMod+`放入CDDA的`data/mods`目录下，重启游戏。

| 语言      | 链接             |
|---------|----------------|
| 日本語     | [点击跳转](/ja-JP) |
| English | [点击跳转](/en-US) |
| 简体中文    | [点击跳转](/zh-CN) |


## 注意
- 由于无法联系，我没有获得原始作者的授权，如果造成困惑，请联系我移除。
- 原作者的网盘[https://drive.google.com/drive/folders/1EHPazdmx9to86IWN7zxkvFjPiUmsFGZl](https://drive.google.com/drive/folders/1EHPazdmx9to86IWN7zxkvFjPiUmsFGZl)。
- 这个升级可能不太负责，由于我没制作过CDDA Mod，看了下其他Mod的JSON格式和cdda源码花了半宿照葫芦画瓢把原有json格式升级，这其中我移除了一些已经不支持的`flag`如`FANCY`等，另外最新的mod要求物品体积和重量需要精确到单位，出于偷懒我直接改成`ml`和`g`，当然没什么大碍，觉得不科学可以自己改一下，不过主要是为了这些tileset来的，平衡性？再说吧.jpg
- 如果启动游戏弹出迷之报错，忽略就完事了，基本测试是没有问题的，管他这那的懒的改了hhhh

## 工具
- `utils`包含了临时写的一个`json`升级工具和翻译工具，具体阅读[utils/README.md](utils/README.md)。

## 协议
- 这个Mod的原作者是`ramentenpura`，我只是移植和翻译，一切版权归原作者所有。