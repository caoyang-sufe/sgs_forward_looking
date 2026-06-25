# 三国杀一将成名观星前瞻教程

本教程适用于浏览器页端访问三国杀一将成名（https://web.sanguosha.com/）

登录游戏，监听界面抓取如下几个数据包：

- sgsGame.sgs, sgsGame.min.js, Config.sgs, resc 四个文件
  - sgsGame.sgs 和 sgsGame.min.js 直接检索数据包即可，很容易找到，这两个包含了整个游戏的主要运行逻辑，相当于游戏的主程序
  - Config.sgs 中包含了卡牌描述相关的内容，目前路径是 https://web.sanguosha.com/10/pc/res/config/Config.sgs
  - resc是辅助解密的一个文件，可能是密钥，路径是 https://web.sanguosha.com/10/pc/libs/min/resc
  
获取了这4个文件之后，将他们放置在当前目录下，根据不同的.sgs文件使用不同的解压命令：

```bash
python sgs_decrypt.py SgsGame.sgs --extract-zip
python sgs_decrypt.py Config.sgs --extract-zip
python sgs_decrypt.py TavernChessConfig.sgs -o TavernChessConfig.json
```

如需获取自走棋相关内容，解压Config.sgs获得的文件夹中有一个TavernChessConfig.sgs，继续对它进行解压，即可获得对应的JSON文件，其中包含了自走棋所有的配置数据。