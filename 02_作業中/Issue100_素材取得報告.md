# Issue #100　Blender素材の取得調査（2026-12-18）

取得・登録は0/6件。全行とも素材ID未発行、保管先なし、サイズ・SHA-256未測定、Blender 5.0.0での読込・頂点数・メッシュ数・描画は未検証。下記の表記案は未加工の座標原本用。教材化時に加工内容を追記する。

|候補|ライセンスとクレジット案|公式表示からの注意点・保留理由|
|---|---|---|
|2RH1|Cherezov V. et al. / ATCG3D / GPCR Network, [PDB 2RH1](https://www.rcsb.org/structure/2RH1), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 原本改変なし。|β2受容体のA鎖内にT4リゾチームを融合、変異3件。鎖単位で融合部を除けない。天然型として示さない。|
|1BNA|Drew H.R. et al., [PDB 1BNA](https://www.rcsb.org/structure/1BNA), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 原本改変なし。|B-DNAの12塩基対モデル。タンパク質融合は対象外。二本鎖を保持し、長鎖DNA全体の形状へ一般化しない。|
|1NN2|Varghese J.N. & Colman P.M., [PDB 1NN2](https://www.rcsb.org/structure/1NN2), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 原本改変なし。|インフルエンザAの酵素。生物学的集合体はC4四量体。単量体を全体として示さない。|
|1HVR|Chang C.-H., [PDB 1HVR](https://www.rcsb.org/structure/1HVR), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), 原本改変なし。|HIV-1プロテアーゼのC2二量体。両鎖と阻害剤を保持し、遊離状態と区別。|
|[Heart-male v1.3 GLB](https://apps.humanatlas.io/kg-explorer/ref-organ/heart-male/v1.3)|CC BY 4.0は未確定、表記保留|公式ビューアから版固有の作者・利用条件・AI制限を読み取れず。|
|[Chemistry Set](https://polyhaven.com/a/chemistry_set)|[Poly Haven](https://polyhaven.com/license) の素材共通表示はCC0。作者と版の照合まで表記保留|AI研究への利用例あり。プレビューは対象外。配布ファイルと個別条件の確認が必要。|

[wwPDBの利用方針](https://www.k8s.wwpdb.org/about/usage-policies) の表示記録 “Data files contained in the PDB archive are available under the CC0 1.0 Universal (CC0 1.0) Public Domain Dedication.” 座標データは商用・改変・再配布可、帰属推奨。方針にAI禁止記載は見当たらない。サイト画像には適用しない。

作業環境から files.rcsb.org、cdn.humanatlas.io、api.polyhaven.com、dl.polyhaven.org へのHTTPS接続は curl (7)。Web閲覧結果から原本のバイト列は復元しない。再開時は公式配布条件を再確認し、PDB全件で原本の融合領域・鎖・糖鎖・水・リガンドを照合する。加工物は別保存。10MB超は台帳のみ。採番前に開いているPRを再照合し、PR #96のMAT-0095/0096は再利用しない。
