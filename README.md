# 三国杀一将成名观星前瞻教程

本教程适用于浏览器页端访问三国杀一将成名（https://web.sanguosha.com/）

登录游戏，监听界面抓取如下几个数据包：

- sgsGame.sgs, sgsGame.min.js, Config.sgs, resc 四个文件
  - sgsGame.sgs 和 sgsGame.min.js 直接检索数据包即可，很容易找到，这两个包含了整个游戏的主要运行逻辑，相当于游戏的主程序
    - https://web.sanguosha.com/10/pc/sgsGame.sgs
	- https://web.sanguosha.com/10/pc/libs/min/sgsGame.min.js
  - Config.sgs 中包含了卡牌描述相关的内容，目前路径是 https://web.sanguosha.com/10/pc/res/config/Config.sgs
  - resc是辅助解密的一个文件，可能是密钥，路径是 https://web.sanguosha.com/10/pc/libs/min/resc
  
获取了这4个文件之后，将他们放置在当前目录下，根据不同的.sgs文件使用不同的解压命令：

```bash
python sgs_decrypt.py SgsGame.sgs --extract-zip
python sgs_decrypt.py Config.sgs --extract-zip
python sgs_decrypt.py TavernChessConfig.sgs -o TavernChessConfig.json
```

如需获取自走棋相关内容，解压Config.sgs获得的文件夹中有一个TavernChessConfig.sgs，继续对它进行解压，即可获得对应的JSON文件，其中包含了自走棋所有的配置数据。

---

# 260802 补充关键源码和关键数据

**一些小伙伴可能想要自己实现其他功能，这里提供一些抓取的关键源码和配置数据，以及一个fewshot的prompt模板，需要用到 [https://github.com/caoyang-sufe/sgscodex](https://github.com/caoyang-sufe/sgscodex) 中已有的一些JS脚本作为附件，推荐 coding 能力较为突出的 deepseek，即可迅速实现想要的功能**

`./source`文件夹下补充一些关键的源码和抓取的配置数据，由于`SgsGame.sgs`和`Config.sgs`解压数据太大，因此没有上传，需要的自行抓取。

- `./source/all_tavernchess_classes.txt`: 从`main.js`(即`SgsGame.sgs`解压得到的源码主程序)中抽取的所有和TavernChess相关的类，每行是一个类的源码
- `./source/TavernChessConfig.sgs`: 从`Config.sgs`解压得到的`TavernChessConfig.sgs`，可以用于测试命令`python sgs_decrypt.py TavernChessConfig.sgs -o TavernChessConfig.json`，解压结果即自走棋配置JSON数据
- `./source/ChessConf.csv`: 棋子配置数据（表格，从`TavernChessConfig.sgs`解压JSON中摘取，截至260717）
- `./source/ChessSpellConf.csv`: 锦囊配置数据（表格，从`TavernChessConfig.sgs`解压JSON中摘取，截至260717）
- `prompt-deepseek-实现其他功能.txt`: **用于让deepseek帮助你实现功能的提示词**