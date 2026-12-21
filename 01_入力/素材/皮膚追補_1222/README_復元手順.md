# 皮膚追補素材の受け渡し（2026-12-22）

CodexのPC側でRCSB接続失敗・Drive素材未発見だったため、取得済み原本を分割転送する。
このブランチは素材受け渡し専用。mainへマージしない。復元は作業フォルダで行い、原本は上書きしない。

## 中身
- `skin_pdb29.tar.gz.b64.part00`〜`part04`: PDB実構造29件（MAT-0108の10件＋MAT-0109の19件）のCIF原本をtar.gz化しbase64分割したもの
  - 復元後 `skin_pdb29.tar.gz` SHA-256: `92712757817ba81457f0b609baa864a225fc064166750c5e6e77fb6c169570bd`
  - 展開後、各CIFのSHA-256を `MAT-0108_皮膚関連実構造セット.md` / `MAT-0109_皮膚薬作用点実構造セット.md` の表と照合すること。不一致なら停止報告。
- `VH_F_Skin.glb.gz.b64.part00`〜`part04`: HRA skin-female v1.2 `VH_F_Skin.glb`（22,959,832 bytes、CC BY 4.0）をgzipしbase64分割したもの
  - 復元後 `VH_F_Skin.glb.gz` SHA-256: `2b89f5c35213304faa8732f159e4fdc798bbef34f25dc84d79f618a11d42d3c8`
  - 展開後 `VH_F_Skin.glb` SHA-256: `b658bd4ffd01e0b11ba225779c9a6dd40568917a9d559d5148ba231bdec1c270`
  - クレジット: skin-female v1.2 / HuBMAP Human Reference Atlas / CC BY 4.0（https://creativecommons.org/licenses/by/4.0/、出典 https://purl.humanatlas.io/ref-organ/skin-female/v1.2）
- 男性版 `VH_M_Skin.glb`（5,931,700 bytes、SHA-256 `8cab299d04323e6364938a271647df5671138a2177f412e741a0d6bd4536ee1c`）は容量のため未同梱。女性版を主とし、男性版切替は未達として報告すること。

## 復元（PowerShell、作業フォルダで実行）
```powershell
git fetch origin assets-skin-1222
git checkout origin/assets-skin-1222 -- "01_入力/素材/皮膚追補_1222"
$dir = "01_入力\素材\皮膚追補_1222"
foreach ($name in @("skin_pdb29.tar.gz","VH_F_Skin.glb.gz")) {
  $b64 = (Get-ChildItem "$dir\$name.b64.part*" | Sort-Object Name | ForEach-Object { Get-Content $_.FullName -Raw }) -join ""
  [IO.File]::WriteAllBytes("$dir\$name", [Convert]::FromBase64String($b64))
  Get-FileHash "$dir\$name" -Algorithm SHA256
}
tar xzf "$dir\skin_pdb29.tar.gz" -C $dir
# VH_F_Skin.glb.gz は .NET GZipStream 等で展開し、展開後SHA-256を照合すること
```
