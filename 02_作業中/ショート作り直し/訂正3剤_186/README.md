# 訂正3剤の分割受け取り（#186）

#184 の MP4 をバイナリ分割。6個を同じフォルダに保存し、そこで PowerShell を開いて以下を実行します。各組を 01、02 の順で連結し、表示された SHA-256 を下表と照合してください。同名ファイルがある場合は上書き確認で N を選び、空のフォルダにパートだけをコピーしてやり直してください。

```powershell
cmd /c 'copy /b /-y C3_05.part01+C3_05.part02 "ショート作り直し_C3_05_ゾニサミド.mp4"'
Get-FileHash -Algorithm SHA256 -LiteralPath 'ショート作り直し_C3_05_ゾニサミド.mp4' | Select-Object -ExpandProperty Hash
cmd /c 'copy /b /-y C3_07.part01+C3_07.part02 "ショート作り直し_C3_07_スボレキサント.mp4"'
Get-FileHash -Algorithm SHA256 -LiteralPath 'ショート作り直し_C3_07_スボレキサント.mp4' | Select-Object -ExpandProperty Hash
cmd /c 'copy /b /-y H12.part01+H12.part02 "ショート追加_抗ウイルス_肝炎_12_ベルパタスビル.mp4"'
Get-FileHash -Algorithm SHA256 -LiteralPath 'ショート追加_抗ウイルス_肝炎_12_ベルパタスビル.mp4' | Select-Object -ExpandProperty Hash
```

|原本|bytes|SHA-256|パート（bytes）|
|---|---:|---|---|
|ショート作り直し_C3_05_ゾニサミド.mp4|1692476|0a6a53ae129a7790f5d182ac17b7f3866bf9b93e971a46d1b4708e82a27e9618|C3_05.part01 (900000) → C3_05.part02 (792476)|
|ショート作り直し_C3_07_スボレキサント.mp4|1528137|0a2b40c1160f9f6e9db2f253655a00aba05a6ca7b2210fea44be977fb27b6719|C3_07.part01 (900000) → C3_07.part02 (628137)|
|ショート追加_抗ウイルス_肝炎_12_ベルパタスビル.mp4|1574982|7c6f8cb956c1290bfc3722bbb1aa568e3b2f67763fd31ab9662602b1ba2d90cc|H12.part01 (900000) → H12.part02 (674982)|
