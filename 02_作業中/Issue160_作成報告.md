# Issue #160 作成報告

Codex 作。両モデルは拡大模式図で実寸・実構造ではありません。部品別コレクション、透視外殻、三点照明、日本語メッシュ文字、クレジットを収録。断面用の非表示キューブで切断位置を調整できます。カメラは正面から切断面内の代表細胞・膜受容体へ接近します。下流経路は主に文字と矢印で示しています。

## 使用素材と SHA-256

01_入力/素材/models の既存2点は CC0 1.0 https://creativecommons.org/publicdomain/zero/1.0/ 。現物のハッシュはモデル一覧の先頭値と異なり配布原本との一致は未確認。

- https://www.rcsb.org/structure/2RH1 Cherezov V. ほか。融合タンパク質を含むCα座標を縮尺変更・曲線化。04cb0bb6b8a85e396251aa43a7c6c717b5320bbdea4b980b809aac8a7467f8b0
- https://www.rcsb.org/structure/1BNA Drew H.R. ほか。糖C1′座標を鎖別に縮尺変更・曲線化。d7e8d8a695a73f692faeae08377050570c011adfac369583e9d67a3401b78092

files.rcsb.org/download の mmCIF 取得はすべて TCP 443 接続失敗（curl 7）。試行 ID は 4PXZ、2VDM、4YAY、1IVO、1A52、1EQG、2HHB、1TUP、1NFI、1HWG、1EER、1BSX。新規取得なし。上記2構造以外は自作模式表現。血小板の膜輸送はCaポンプを例示。

## 検証

Blender 5.0.0 で両ファイルを再読込し、Cycles OptiX RTX 5070 Ti で各1・60・120フレームを1280×720描画。温度は断続測定で20～23℃。キャッシュ書込先の警告あり。全120枚の連続描画、他環境、全ラベルの字形は未検証。拡大時は周辺ラベルが画角外になります。

## 完成ファイルと SHA-256

- 03_完成/デフォルトモデル_シグナル伝達.blend  7272206 bytes  497D2F2B8BA1ED4E9647F26AF119173D266C4A1934FABB50096998529061F9CE
- 03_完成/デフォルトモデル_血液血球.blend  6412238 bytes  973E1EEB4A57F1CF5529130DBF087CC4B408F0D62D6E84EC0F7D78131084B5BA
