# Issue #198 UE 5.9 と BodyExplorer

2026-12-20 11:00 JST。ローカル調査完了。UE 5.9.0 の主要ファイルは配置済み。起動とインストールの完全性は未検証。

| 確認項目 | 結果（実測値） | 根拠（パス・バージョン・容量） | 未検証・残り |
|---|---|---|---|
| エディター | あり、更新日時 2026-12-20 03:19:58 JST | `E:\UnrealEngine\UE_5.9\Engine\Binaries\Win64\UnrealEditor.exe` | 起動未実施 |
| バージョン | ファイル・製品とも `++UE5+Release-5.9-CL-61469031` | `Engine\Build\Build.version` も 5.9.0、CL 61469031 | 版の照合完了 |
| 容量・途中の兆候 | 31.39 GiB、261,739 ファイル。exe 欠落など明確な途中の兆候なし | UE_5.9 配下の隠しファイルを含む論理サイズ合計、列挙エラー0。Templates に TP_BlankBP、FeaturePacks 直下に9ファイル | .egstore の存在だけでは進行状態は不明。Launcher のダウンロード状況・選択オプション未確認 |
| 他バージョン | 調査先ではなし | `E:\UnrealEngine` 直下は UE_5.9 のみ。C の Program Files と Program Files (x86) の Epic Games 配下、`E:\Epic Games` に候補なし | 任意の別配置は未調査。ユーザー別 Epic Games 配下は列挙権限なし |
| Launcher | 実行中のプロセスから確認 | `C:\Users\tengb\AppData\Local\Epic Games\Launcher\EpicGamesLauncher.exe` | ログイン操作なし |
| プロジェクト | 空、.uproject なし | `E:\UEProjects\BodyExplorer` 直下は隠し項目込み0件 | 作成前で停止。E は書込許可範囲外 |
| E 空き | 112.65 GiB | Get-PSDrive E の Free を 2³⁰ で除算 | 前日との差の原因は未調査 |

## 次の操作（たねさん）

Launcher の Unreal Engine → ライブラリで 5.9 の表示を確認。ダウンロード中なら完了を待ち、一時停止なら再開する。タイルのメニューでオプション（Core Components と Templates & Feature Packs を選択、Engine Source と Starter Content は外す）を確認し、不足が疑われる場合は検証を実施。起動可能になったら以下を PowerShell にまとめて貼り付ける。

既存の空フォルダに Blank（Blueprint）の設定とプロジェクト定義を使って作成する。Starter Content はコピーしない。途中で止まった場合は残ったファイルを確認し、自動削除しない。

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $ue = 'E:\UnrealEngine\UE_5.9'
    $editor = "$ue\Engine\Binaries\Win64\UnrealEditor.exe"
    $src = "$ue\Templates\TP_BlankBP"
    $dst = 'E:\UEProjects\BodyExplorer'
    $project = "$dst\BodyExplorer.uproject"
    if (!(Test-Path -LiteralPath $editor -PathType Leaf)) { throw 'UE 5.9 が見つかりません' }
    if (!(Test-Path -LiteralPath $dst -PathType Container) -or (Get-ChildItem -LiteralPath $dst -Force)) { throw '作成先が存在しないか、空ではありません' }
    $data = Get-Content -LiteralPath "$src\TP_BlankBP.uproject" -Raw | ConvertFrom-Json
    $data.EngineAssociation = '5.9'
    foreach ($name in 'DatasmithImporter','Interchange','InterchangeEditor') {
        $data.Plugins += [pscustomobject]@{Name=$name; Enabled=$true}
    }
    $null = New-Item -ItemType Directory -Path "$dst\Config","$dst\Content"
    foreach ($ini in Get-ChildItem "$src\Config\Default*.ini" -File) {
        [IO.File]::Copy($ini.FullName, "$dst\Config\$($ini.Name)", $false)
    }
    $null = New-Item -ItemType File -Path $project -Value ($data | ConvertTo-Json -Depth 10)
    Start-Process -FilePath $editor -ArgumentList $project
}
```

1. 編集 → プラグインで Datasmith Importer と glTF Importer を検索し、利用可能なら有効化して再起動。この環境では独立した GLTFImporter.uplugin が見つからず、Interchange 配下に UnrealEditor-GLTFCore.dll を確認したため、手順では Interchange と InterchangeEditor を有効にした。小さな glTF コピーで読み込みを確認する。
2. 臓器・細胞・受容体モデルの原本を保持し、別名で書き出した FBX／glTF コピーだけを取り込む。縮尺、向き、体内からの面の見え方を確認する。
3. Blueprint で Pawn に Camera と FloatingPawnMovement を追加。物理シミュレーションと重力を切り、前後・左右・上下入力を Add Movement Input に接続する。Auto Possess Player を Player 0 にして配置し、Play で落下せず体内を自由移動できるか確認する。
