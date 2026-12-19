# 臓器デフォルトモデルの復元（Issue #146）

各PRの `03_完成/` にある原本をBase64に変換し、改行なしのASCIIで分割しました。最終パート以外は各900,000バイトです。

| PR | 元ファイル名 | バイト数 | SHA-256 | パート数 | 最終パートのバイト数 |
|---|---|---:|---|---:|---:|
| #143 | デフォルトモデル_肝臓.blend | 3252342 | `113A74BAEC23209853F9D0E533D76C5FDB51A017FB229FB1FE5214F18AB7E771` | 5 | 736456 |
| #144 | デフォルトモデル_肺.blend | 9840353 | `467635e279468c793df6efa5df23310391bb05128b9c6597de87f0f6d4eea42a` | 15 | 520472 |
| #145 | デフォルトモデル_小腸.blend | 1638015 | `6a46572614e919e0efefb8c3dcec276d730bfab915c639611547e34389a9d0bf` | 3 | 384020 |
| #145 | デフォルトモデル_大腸.blend | 1357302 | `9bb2f45af6ac39be11c98b0eac88782fa9f50508286d38ecb8758227f7cf6007` | 3 | 9736 |

## 復元手順

1. このフォルダの全26パートを同じ場所に保存します。
2. 臓器ごとに `肝臓.blend.b64.part01` のようなファイルを01から表のパート数まで番号順に連結し、まとめてBase64復号します。
3. 復号後のバイト数とSHA-256が表に一致したものだけを元ファイル名でDrive「素材ライブラリ」に保管します。

以下をパートのあるフォルダでPowerShell 7.2以降から実行すると、照合後に元の名前で保存できます。同名ファイルがある場合は停止します。

```powershell
$ErrorActionPreference = 'Stop'
$models = @(
    @('肝臓', 5, 3252342, '113A74BAEC23209853F9D0E533D76C5FDB51A017FB229FB1FE5214F18AB7E771'),
    @('肺', 15, 9840353, '467635e279468c793df6efa5df23310391bb05128b9c6597de87f0f6d4eea42a'),
    @('小腸', 3, 1638015, '6a46572614e919e0efefb8c3dcec276d730bfab915c639611547e34389a9d0bf'),
    @('大腸', 3, 1357302, '9bb2f45af6ac39be11c98b0eac88782fa9f50508286d38ecb8758227f7cf6007')
)
foreach ($model in $models) {
    $name, $count, $size, $hash = $model
    $parts = foreach ($i in 1..$count) {
        Get-Content -Raw -LiteralPath ("{0}.blend.b64.part{1:00}" -f $name, $i)
    }
    $data = [Convert]::FromBase64String(($parts -join ''))
    if ($data.Length -ne $size -or [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($data)) -ne $hash) {
        throw "$name の照合に失敗しました"
    }
    $out = [IO.File]::Open((Join-Path $PWD "デフォルトモデル_$name.blend"), 'CreateNew')
    try { $out.Write($data, 0, $data.Length) } finally { $out.Dispose() }
}
```
