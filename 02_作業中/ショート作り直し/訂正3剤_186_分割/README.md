# 訂正3剤の復元（Issue #186）

原本は PR #185 の codex/issue-184-50489919555 にある 02_作業中/ショート作り直し/訂正3剤_184/ 内の3本。各パートはバイナリのまま保存してください。

このフォルダで Windows のコマンドプロンプト（cmd.exe）を開き、各組のコマンドを実行します。既存の同名ファイルがある場合は上書きせず中止してください。復元後にファイルサイズと certutil の出力を下記の値と照合してください。

## ショート作り直し_C3_05_ゾニサミド.mp4

- 原本 1692476 bytes
- SHA-256 0A6A53AE129A7790F5D182AC17B7F3866BF9B93E971A46D1B4708E82A27E9618
- 01.part01 (900000 bytes) → 01.part02 (792476 bytes)

```bat
copy /-Y /B 01.part01+01.part02 "ショート作り直し_C3_05_ゾニサミド.mp4"
certutil -hashfile "ショート作り直し_C3_05_ゾニサミド.mp4" SHA256
```

## ショート作り直し_C3_07_スボレキサント.mp4

- 原本 1528137 bytes
- SHA-256 0A2B40C1160F9F6E9DB2F253655A00ABA05A6CA7B2210FEA44BE977FB27B6719
- 02.part01 (900000 bytes) → 02.part02 (628137 bytes)

```bat
copy /-Y /B 02.part01+02.part02 "ショート作り直し_C3_07_スボレキサント.mp4"
certutil -hashfile "ショート作り直し_C3_07_スボレキサント.mp4" SHA256
```

## ショート追加_抗ウイルス_肝炎_12_ベルパタスビル.mp4

- 原本 1574982 bytes
- SHA-256 7C6F8CB956C1290BFC3722BBB1AA568E3B2F67763FD31AB9662602B1BA2D90CC
- 03.part01 (900000 bytes) → 03.part02 (674982 bytes)

```bat
copy /-Y /B 03.part01+03.part02 "ショート追加_抗ウイルス_肝炎_12_ベルパタスビル.mp4"
certutil -hashfile "ショート追加_抗ウイルス_肝炎_12_ベルパタスビル.mp4" SHA256
```
