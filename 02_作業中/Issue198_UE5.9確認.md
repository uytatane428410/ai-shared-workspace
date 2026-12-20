# Issue #198　UE 5.9 と BodyExplorer（PR本文用）

2026-12-20 10:38～10:39 JST。配置確認は完了。エディターの起動とプロジェクト作成はユーザー作業待ちで停止。

| 確認項目 | 結果（実測値） | 根拠（パス・バージョン・容量） | 未検証・残り |
|---|---|---|---|
| UE 本体 | 完了。5.9.0、CL 61469031 | E:\UnrealEngine\UE_5.9 の Engine\Build\Build.version と Engine\Binaries\Win64\UnrealEditor.exe。FileVersion・ProductVersion とも ++UE5+Release-5.9-CL-61469031、更新 2026-12-20 03:19:58 JST | 起動未検証 |
| 容量・途中の兆候 | 261,739 ファイル、33,701,821,672 bytes（31.39 GiB、論理サイズ合計） | 本体直下に Templates\TP_BlankBP、FeaturePacks、ToolComplete.txt、.egstore あり。実行ファイル欠落や極端な小容量の兆候なし | .egstore の存在だけでは進行中と判断できない。全ファイルの整合性、選択オプション、ダウンロード状態は未確認 |
| 他の UE | 確認範囲で他版なし | E:\UnrealEngine 直下は UE_5.9 のみ。C:\Program Files\Epic Games、E:\Epic Games、E:\Program Files\Epic Games は存在せず。C:\Program Files (x86)\Epic Games 直下に UE なし | 任意の保存先は網羅せず |
| Epic Games Launcher | 実行中 | Get-Process で C:\Users\tengb\AppData\Local\Epic Games\Launcher\EpicGamesLauncher.exe を確認 | ファイル直接照会はアクセス拒否 |
| プロジェクト | 停止。空、.uproject なし | E:\UEProjects\BodyExplorer の隠し項目込みで 0 件 | E は書込範囲外。作成・起動なし |
| E 空き | 112.65 GiB | Get-PSDrive E の Free は 120,952,193,024 bytes | 測定時点のみ |

## たねさんのローカル作業

Launcher の Unreal Engine → ライブラリ → エンジンバージョンで 5.9 の表示を確認。更新・インストール中なら完了を待つ。起動できない場合はタイルのメニューから「検証」を選ぶ。オプションは Core Components と Templates & Feature Packs を選択し、Engine Source と Starter Content は外す。

次のブロックを PC の PowerShell にまとめて貼り付ける。実機で確認した Blank（Blueprint）の設定とプロジェクト定義を使い、Starter Content は追加しない。ウィザードを通さず作成する手順で、構文のみ検証済み。途中で失敗したら生成物を確認し、既存ファイルは削除しない。

~~~powershell
& {
    $ErrorActionPreference = 'Stop'
    $root = 'E:\UnrealEngine\UE_5.9'
    $editor = "$root\Engine\Binaries\Win64\UnrealEditor.exe"
    $src = "$root\Templates\TP_BlankBP"
    $dst = 'E:\UEProjects\BodyExplorer'
    $project = "$dst\BodyExplorer.uproject"
    if (!(Test-Path $editor -PathType Leaf)) { throw 'UnrealEditor.exe がありません' }
    if (Get-ChildItem -LiteralPath $dst -Force) { throw '保存先が空ではありません' }
    $def = Get-Content "$src\TP_BlankBP.uproject" -Raw | ConvertFrom-Json
    $def.EngineAssociation = '5.9'
    $def.Plugins += @('DatasmithImporter','Interchange','InterchangeEditor') | ForEach-Object {
        @{ Name = $_; Enabled = $true }
    }
    New-Item -ItemType Directory -Path "$dst\Config","$dst\Content" | Out-Null
    foreach ($ini in Get-ChildItem "$src\Config\Default*.ini" -File) {
        [IO.File]::Copy($ini.FullName, "$dst\Config\$($ini.Name)", $false)
    }
    $def | ConvertTo-Json -Depth 10 | Out-File $project -Encoding utf8 -NoClobber
    Start-Process -FilePath $editor -ArgumentList $project
}
~~~

1. 編集 → プラグインで Datasmith Importer と glTF Importer を確認し、無効なら有効化して再起動。今回の Plugins 配下に独立した glTFImporter.uplugin は見つからず、Interchange 内に UnrealEditor-GLTFCore.dll を確認。独立項目がなければ上記で有効にした Interchange 経由で小さな glTF の読み込みを試す。実際の対応は未検証。
2. 空のレベルを保存し、既存の臓器・細胞・受容体モデルは別名で FBX または glTF に書き出したコピーだけを取り込む。原本は上書きせず、まず臓器1点で縮尺・向き・材質を確認する。
3. Pawn の Blueprint に Camera と FloatingPawnMovement を追加し、物理シミュレーションと重力を無効化。Auto Possess Player を Player 0 にし、WASD で前後左右、E/Q で上下、マウスで視点を操作できるよう入力を割り当てる。体内に配置し、Play で落下せず内部を通過できるか確認する。
