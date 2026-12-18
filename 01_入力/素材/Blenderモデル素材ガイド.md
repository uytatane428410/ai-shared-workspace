# Blenderモデル素材ガイド

学習動画・音声制作でBlender用3Dモデルを使うときの素材一覧と手順。素材の権利情報の正本は[素材台帳](素材台帳.md)と各詳細ファイルであり、このガイドは使い方のまとめである。個別Issueに指示がなくても、制作前に台帳とこのガイドを確認する。

## 登録モデル一覧（Issue #100、2026-12-18取得）

| 素材ID | 素材 | ライセンス | 主な用途 |
|---|---|---|---|
| MAT-0097 | PDB 2RH1 ヒトβ2アドレナリン受容体（カラゾロール結合、T4リゾチーム融合体） | CC0 1.0 Universal | 受容体・作動薬/拮抗薬の立体構造、β2受容体の教材 |
| MAT-0098 | PDB 1BNA B-DNAドデカマー（12塩基対） | CC0 1.0 Universal | DNA構造、遺伝子・核酸の教材 |
| MAT-0099 | PDB 1NN2 インフルエンザAノイラミニダーゼ | CC0 1.0 Universal | 抗インフルエンザ薬、酵素阻害の教材 |
| MAT-0100 | PDB 1HVR HIV-1プロテアーゼ＋阻害剤XK2 | CC0 1.0 Universal | 抗HIV薬、プロテアーゼ阻害の教材 |
| MAT-0101 | Poly Haven Chemistry Set 1k（.blend＋テクスチャ5点） | CC0 1.0 Universal | 実験・調剤・化学の場面背景、小物 |
| MAT-0102 | Human Reference Atlas Heart-male v1.3（3d-vh-m-heart.glb） | CC BY 4.0 International | 心臓の位置・構造、心血管系の教材 |

保管場所は `01_入力/素材/models/` 配下。原ファイルは未改変で保存し、加工版は別ファイルにする（上書きしない）。

## 使ってはいけない素材

- AI使用禁止（NoAI・AI利用制限）の素材
- CC BY-SA等の継承条件、ND、非商用限定の素材
- ログイン・アカウント作成・規約同意が必要な素材
- 台帳未登録・ライセンス未確認・条件不明の素材

新規取得時は公式配布元でライセンス名と版、商用・改変・再配布、クレジット、AI制限を取得時に確認し、台帳へ登録してから使う。候補リストの記載だけで可と判断しない。

## Blenderでの描画手順の目安

1. 読み込み: GLBはglTFインポーター、CIF（PDB）はMolecular Nodes等のPDB/mmCIF対応アドオン、.blendはそのまま開く（テクスチャは `textures/` 相対パスを維持）。
2. スケール: 臓器モデルは実寸、分子モデルはÅ単位のため、教材の画面に合わせて全体を正規化し、スケール変更は変更点として台帳詳細へ記録する。
3. カメラ: 作用部位・結合部位が画面中央に来る構図を基本とし、回転はゆっくり（1回転8秒以上）して字幕と競合させない。
4. ライティング・マテリアル: 3点照明を基本とし、分子はリボン＋表面、リガンドはスティック等で色分けして区別する。融合部分・余分な鎖は除去し、除去した旨を変更点に記録する。
5. レンダリング: 1920×1080（ショートは1080×1920）、字幕帯と重ならない余白を確保する。段階図やスライドで十分な場面では無理にBlenderを使わず、立体構造や臓器の位置関係などBlenderが効く場面で使う。

## クレジット表記文（台帳の完成文をそのまま転載）

- MAT-0097: PDB 2RH1 ヒトβ2アドレナリン受容体（カラゾロール結合、T4リゾチーム融合体） / Cherezov, V. ほか（RCSB PDB登録者） / CC0 1.0 Universal（https://creativecommons.org/publicdomain/zero/1.0/）/ 出典: https://www.rcsb.org/structure/2RH1 / 改変なし（改変した場合は変更点を追記）

- MAT-0098: PDB 1BNA B-DNAドデカマー（12塩基対） / Drew, H.R. ほか（RCSB PDB登録者） / CC0 1.0 Universal（https://creativecommons.org/publicdomain/zero/1.0/）/ 出典: https://www.rcsb.org/structure/1BNA / 改変なし（改変した場合は変更点を追記）

- MAT-0099: PDB 1NN2 インフルエンザAノイラミニダーゼ / Varghese, J.N.; Colman, P.M.（RCSB PDB登録者） / CC0 1.0 Universal（https://creativecommons.org/publicdomain/zero/1.0/）/ 出典: https://www.rcsb.org/structure/1NN2 / 改変なし（改変した場合は変更点を追記）

- MAT-0100: PDB 1HVR HIV-1プロテアーゼ＋阻害剤XK2 / Lam, P.Y. ほか（RCSB PDB登録者） / CC0 1.0 Universal（https://creativecommons.org/publicdomain/zero/1.0/）/ 出典: https://www.rcsb.org/structure/1HVR / 改変なし（改変した場合は変更点を追記）

- MAT-0101: Poly Haven Chemistry Set 1k（.blend＋テクスチャ5点） / Jiří Ptáček（Poly Haven） / CC0 1.0 Universal（https://creativecommons.org/publicdomain/zero/1.0/）/ 出典: https://polyhaven.com/a/chemistry_set / 改変なし（改変した場合は変更点を追記）

- MAT-0102: Human Reference Atlas Heart-male v1.3（3d-vh-m-heart.glb） / Kristen Browne, Heidi Schlehlein（HuBMAP / Human Reference Atlas） / CC BY 4.0 International（https://creativecommons.org/licenses/by/4.0/）/ 出典: https://apps.humanatlas.io/kg-explorer/ref-organ/heart-male/v1.3 / 改変なし（改変した場合は変更点を追記）

通常動画は末尾2〜3秒、ショートは末尾1〜2秒を基本とし、台本末尾の「出典・クレジット」にも同じ文を載せる。
