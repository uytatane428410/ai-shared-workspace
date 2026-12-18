# Issue #100 素材取得報告（Muse側取得、2026-12-18）

Codex制作環境は配布サーバーへ接続できず原本取得0/6件だった（PR #101〜#103）。Muse側で公式配布元から6件すべてを取得し、ライセンス表示（NoAI・SA・ND・非商用・ログイン必須でないこと）とSHA-256を確認した。

| 素材ID | 素材 | ライセンス | サイズ | SHA-256（先頭） |
|---|---|---|---|---|
| MAT-0097 | PDB 2RH1 ヒトβ2アドレナリン受容体（カラゾロール結合、T4リゾチーム融合体） | CC0 1.0 Universal | 468375 bytes | d6ea480f35d4… |
| MAT-0098 | PDB 1BNA B-DNAドデカマー（12塩基対） | CC0 1.0 Universal | 100712 bytes | 76d550f32963… |
| MAT-0099 | PDB 1NN2 インフルエンザAノイラミニダーゼ | CC0 1.0 Universal | 523890 bytes | afb7be106070… |
| MAT-0100 | PDB 1HVR HIV-1プロテアーゼ＋阻害剤XK2 | CC0 1.0 Universal | 233902 bytes | 88ae65ea8ab9… |
| MAT-0101 | Poly Haven Chemistry Set 1k（.blend＋テクスチャ5点） | CC0 1.0 Universal | 4282714 bytes | e5e365f4cc5e… |
| MAT-0102 | Human Reference Atlas Heart-male v1.3（3d-vh-m-heart.glb） | CC BY 4.0 International | 4071772 bytes | 689df039c8bc… |

- PDB 4件（.cif、テキスト）は本PRに同梱。
- HRA心臓GLBとChemistry Set（.blend＋テクスチャ）はバイナリのためGitHubコネクタで追加できず、PowerShell手順で同じブランチへ追加する（ハッシュ照合付き）。
- 素材台帳へMAT-0097〜0102を登録し、`01_入力/素材/Blenderモデル素材ガイド.md` を新規作成、共同作業ファイルへBlender使用の恒常ルールを追記した。
- Blenderでの実ファイル読込・描画検証は未実施（PC側Codexで次回確認）。
- 自動マージなし。腎クリアランス#57は停止継続。
