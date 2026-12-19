# Issue #157　受容体入りモデル A

Codex が原本を別名保存。1〜48F は原本のカメラ経路を短縮し、49F で代表細胞の膜を示す別カメラに切り替え、120F まで中央の標的へ接近する。全体と拡大図の間にはカットがある。アウトライナーの「拡大｜」以下で部品を切り替える。原本の透視・断面操作は各 Credits を参照。拡大図は自作の模式図で、実寸・実構造ではない。金色の球はリガンド、阻害薬や輸送基質を、矢印は作用の関係を略示する。結合位置や輸送の向きは再現していない。

- 心臓は心筋の筋節と膜二重層に M2、L型 Ca チャネル、β1、Na⁺/K⁺-ATPase、洞房結節の HCN を比較配置。終点は β1。
- 腎臓は糸球体から集合管までの経路と ACE、SGLT2、NKCC2、NCC、V2、AQP2、ENaC、細胞内 MR を表示。異なる部位・膜面を一列に並べた。終点は V2。
- 細胞は核膜・核膜孔・DNA・RNA・オルガネラを保持。GLUT、受容体型チロシンキナーゼ、GPCR、イオンチャネル型、核内受容体を追加。終点は β2。

## 完成ファイル

|ファイル|bytes|SHA-256|
|---|---:|---|
|デフォルトモデル_心臓_受容体入り.blend|7561037|BD8CEDE6CA2FF705BDF59688BBAB880D9C0C3309B264BB6C050F1DC840905D12|
|デフォルトモデル_腎臓_受容体入り.blend|5131113|8E27C1DE9CEF0AE5B9FFF4F8B2E9E4285BDD5E97D0150B41B7E2AE7847F5E000|
|デフォルトモデル_細胞_受容体入り.blend|5218635|F0529913344C8D39C6AE4A5FD8DF994F6490974F334FE66FC1D492657243409C|

## 原本・素材

3原本は指定サイズと各PRまたは Issue110 の SHA-256 に一致。

- PR #117 心臓 C765387FD1005A3D731284CC554310A9AF33639AC967CA46FDCB6F5E5D2052EE
- main の 02_作業中/Issue110 腎臓 CEF889C7ADD33B5372167D146C74F166B7392BE38916382A2C931AF5EA4B1F35
- PR #136 細胞 14D1CEFD716357CF37D773C162FB91DF053FE3356FBFEC74F34CC12185235207

心臓・腎臓は Kristen Browne、Heidi Schlehlein（HuBMAP Human Reference Atlas）の [Heart-male](https://apps.humanatlas.io/kg-explorer/ref-organ/heart-male/v1.3)・[Left-kidney-female](https://apps.humanatlas.io/kg-explorer/ref-organ/kidney-female-left/v1.3) v1.3、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。原形状を保持し撮影変更・模式図追加。

細胞は Codex 原作。既存 CIF は [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。

- [2RH1](https://www.rcsb.org/structure/2RH1) Cherezov V. ほか。鎖Aの受容体部分の Cα を抽出し縮尺変更・曲線化。融合体全体や結合薬は省略。04CB0BB6B8A85E396251AA43A7C6C717B5320BBDEA4B980B809AAC8A7467F8B0
- [1BNA](https://www.rcsb.org/structure/1BNA) Drew H.R. ほか。原本の C4′ 骨格表示を保持。手元の CIF は D7E8D8A695A73F692FAEAE08377050570C011ADFAC369583E9D67A3401B78092

RCSB の files.rcsb.org/download/ へ CIF 取得を試した候補は心臓 2VT4、3UON、8EOG、3KDP、5U6O、腎臓 7VSI、7S1X、8FHG、6BQN、2AA2、7DW9、4NEF、1O86、その他 1IR3、6CNJ、1M2Z、4PYP、4YAY。すべて curl 終了値7（接続不能、HTTP応答なし）。新規取得0件。候補のサブタイプや適合性の精査は未完了。2RH1 以外の追加標的は自作形状で代替。β2 を β1 として流用していない。

## 検証

Blender 5.0.0 で3件を再読込し Boolean の存在を確認。Cycles OptiX（RTX 5070 Ti）で各1・60・120Fを768×432、12サンプルで描画し9枚出力。nvidia-smi の観測最高24℃。全フレーム、原寸描画、全表示切替・断面操作、専門家による内容確認は未検証。後続ジョブで3件と本報告の収録を確認すること。
