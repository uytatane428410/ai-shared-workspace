# Issue #100　原本取得と台帳の照合（2026-12-18）

未取得6件。MAT-0097〜0101は未マージのPR #102の番号を参照。今回の新規登録はMAT-0102のみ。クレジットは未加工原本を使う場合の文案。構造上の注意はPR #101の調査記録に基づき、原子座標との照合は未実施。

|ID・素材|原本用クレジット|注意点と保留理由|保管先／サイズ／SHA-256|Blender|
|---|---|---|---|---|
|MAT-0097 2RH1|Cherezov V. et al. / ATCG3D / GPCR Network, [PDB 2RH1](https://www.rcsb.org/structure/2RH1), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 原本改変なし。|β2受容体のA鎖内にT4リゾチームを融合、変異3件。鎖単位で融合部を除けない。天然型として示さない。 原本接続失敗。|なし／未取得／未取得|未検証|
|MAT-0098 1BNA|Drew H.R. et al., [PDB 1BNA](https://www.rcsb.org/structure/1BNA), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 原本改変なし。|B-DNAの12塩基対モデル。タンパク質融合は対象外。二本鎖を保持し、長鎖DNA全体の形状へ一般化しない。 原本接続失敗。|なし／未取得／未取得|未検証|
|MAT-0099 1NN2|Varghese J.N. & Colman P.M., [PDB 1NN2](https://www.rcsb.org/structure/1NN2), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 原本改変なし。|インフルエンザAの酵素。生物学的集合体はC4四量体。単量体を全体として示さない。 原本接続失敗。|なし／未取得／未取得|未検証|
|MAT-0100 1HVR|Chang C.-H., [PDB 1HVR](https://www.rcsb.org/structure/1HVR), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 原本改変なし。|HIV-1プロテアーゼのC2二量体。両鎖と阻害剤を保持し、遊離状態と区別。 原本接続失敗。|なし／未取得／未取得|未検証|
|[MAT-0102 心臓](../01_入力/素材/台帳/MAT-0102.md)|Kristen Browne and Heidi Schlehlein (2024), “3D Reference Organ for Heart, Male v1.3”, HuBMAP, https://doi.org/10.48539/HBM564.WKNG.249 / CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ / 改変なし。|公式メタデータ確認済み。配布先へ接続失敗。|なし／未取得／未取得|未検証|
|MAT-0101 化学器具|Jiří Ptáček, [Chemistry Set](https://polyhaven.com/a/chemistry_set), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 改変なし。|表示版は10 MB超のため台帳のみ。|なし／公式表示39.88 MB／未取得|未検証|

[RCSB 利用条件](https://www.rcsb.org/pages/usage-policy) はPDBアーカイブのデータファイルをCC0 1.0と明記。[Poly Haven](https://polyhaven.com/license) は素材をCC0と表示。商用・改変・再配布可、表示義務なし。CC0にAI用途の制限なし。サイトの画像等は対象外。取得時に追加制限を再確認する。

作業端末では files.rcsb.org の4件、HRA CDN、raw.githubusercontent.com、dl.polyhaven.org へのHTTPS接続が curl (7) で失敗。Blender 5.0.0 の初期設定で bpy.ops.import_scene は fbx と gltf のみ。PDBは座標変換が必要。全件で読込、メッシュ数、頂点数、描画は未検証。
