import json
import pandas

json_path = "./tools/TavernChessConfig.json"
data = json.load(open(json_path, 'r', encoding="utf8"))
data_item = data["ChessConf"]
df = pandas.DataFrame(data_item)
df.to_csv("TavernChessConfig.csv", sep='\t', header=True, index=False)
    