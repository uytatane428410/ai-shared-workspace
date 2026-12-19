# Issue #158 作成報告

Codex 制作。全体・組織内部・代表細胞・二重層・標的分子を別倍率で並べた自作模式図。実寸・実構造ではない。カメラは組織の内部を示す図から細胞へ移動し、AT1、SERT、CCR5 を拡大する。管腔内の飛行や結合様式の再現は行っていない。神経の後膜受容体は種類の比較用。前終末の紫球は小胞。

- 03_完成/デフォルトモデル_血管.blend  1999754 bytes  SHA-256 B9A10D6ED6451E0195E02268AB78B6BEF48874F36FC5D53AE7F683EFDED6C523
- 03_完成/デフォルトモデル_神経.blend  2326262 bytes  SHA-256 66E2A89B06F62E82D83E5DB812D8231E2609C000A100CB38CE94B81449716E28
- 03_完成/デフォルトモデル_リンパ系.blend  1715959 bytes  SHA-256 86662E4E08D4D2A48B5B8FC45C125050AC1B6C089E97E62AA0DB71FF0D47BC3C

## 素材
既存の 2RH1、1BNA、1HVR、1NN2 は対象外。4YAY は未収録。RCSB PDB（https://www.rcsb.org/pages/policies 、座標 CC0 https://creativecommons.org/publicdomain/zero/1.0/ ）を調査。https://files.rcsb.org/download/{ID}.cif に対して下記候補すべて curl 終了値7、HTTPS 接続失敗。候補には適合未確認分を含む。取得0件で原本ハッシュなし。全分子を幾何形状で代替。外部モデルの使用・改変なし。文字は Windows 游ゴシック Bold で組版しメッシュ化。フォントファイルは同梱なし。

4YAY 7B6W 6J8E 6JP5 6CNJ 3UON 6HUP 3KG2 5I6X 7XQ8 6JXR 4MBS 1O86 1M9J 7YRV

## 検証
Blender 5.0.0 で各保存ファイルを再読込し、Cycles OptiX、RTX 5070 Ti、1200×800、1・60・120フレーム計9枚を描画し縮小一覧で確認。約2秒間隔の最高観測値 24 ℃。拡張機能等のキャッシュ書込警告あり。60では周辺の図が一部画面外。全120枚と切替操作後の描画、医学監修は未実施。部品と透視外被はコレクションで切替。断面は動脈外膜・細胞体・皮質などの Boolean を有効化。次は通信可能時の分子座標の照合と置換。