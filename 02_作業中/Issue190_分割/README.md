# 物理薬剤学ポッドキャストの復元

PR #191（codex/issue-190-50494894032）の 02_作業中/Issue190 内の原本を最大900,000バイトずつ分割。各パートは単独再生用ではありません。全パートをリポジトリ外の空のフォルダに保存し、そのフォルダで次の PowerShell を実行してください。既存の同名ファイルは上書きしません。

## 01_薬物の溶解・溶出.mp3

原本 2974730 バイト  
SHA-256 3249C0F3FC94DA809849C37B697C51185B6038C34E8E1C43A47E6B8EDDBFF914

- 01_薬物の溶解・溶出.mp3.part001 （900000 バイト）
- 01_薬物の溶解・溶出.mp3.part002 （900000 バイト）
- 01_薬物の溶解・溶出.mp3.part003 （900000 バイト）
- 01_薬物の溶解・溶出.mp3.part004 （274730 バイト）

## 02_界面化学・表面張力.mp3

原本 6770188 バイト  
SHA-256 7F27A985561F6DC5996E1682F376F0FD2BC897D0F58B2C103C9DB7D06CCCC570

- 02_界面化学・表面張力.mp3.part001 （900000 バイト）
- 02_界面化学・表面張力.mp3.part002 （900000 バイト）
- 02_界面化学・表面張力.mp3.part003 （900000 バイト）
- 02_界面化学・表面張力.mp3.part004 （900000 バイト）
- 02_界面化学・表面張力.mp3.part005 （900000 バイト）
- 02_界面化学・表面張力.mp3.part006 （900000 バイト）
- 02_界面化学・表面張力.mp3.part007 （900000 バイト）
- 02_界面化学・表面張力.mp3.part008 （470188 バイト）

## 03_分散系.mp3

原本 8463616 バイト  
SHA-256 E92A23CC1DFB866EAB8DE1E20108752E07A10D34D5FA163C7AC1F58D5DC80F65

- 03_分散系.mp3.part001 （900000 バイト）
- 03_分散系.mp3.part002 （900000 バイト）
- 03_分散系.mp3.part003 （900000 バイト）
- 03_分散系.mp3.part004 （900000 バイト）
- 03_分散系.mp3.part005 （900000 バイト）
- 03_分散系.mp3.part006 （900000 バイト）
- 03_分散系.mp3.part007 （900000 バイト）
- 03_分散系.mp3.part008 （900000 バイト）
- 03_分散系.mp3.part009 （900000 バイト）
- 03_分散系.mp3.part010 （363616 バイト）

## 復元コマンド

~~~powershell
function Restore-Podcast($name, $count, $hash) {
    $stream = [IO.MemoryStream]::new()
    try {
        foreach ($i in 1..$count) {
            $path = Join-Path $PWD ('{0}.part{1:D3}' -f $name,$i)
            $bytes = [IO.File]::ReadAllBytes($path)
            $stream.Write($bytes,0,$bytes.Length)
        }
        $stream.Position = 0
        if ((Get-FileHash -InputStream $stream -Algorithm SHA256).Hash -ne $hash) { throw "$name SHA-256 不一致" }
        $out = [IO.File]::Open((Join-Path $PWD $name), 'CreateNew')
        try { $stream.WriteTo($out) } finally { $out.Dispose() }
    } finally { $stream.Dispose() }
}
Restore-Podcast '01_薬物の溶解・溶出.mp3' 4 '3249C0F3FC94DA809849C37B697C51185B6038C34E8E1C43A47E6B8EDDBFF914'
Restore-Podcast '02_界面化学・表面張力.mp3' 8 '7F27A985561F6DC5996E1682F376F0FD2BC897D0F58B2C103C9DB7D06CCCC570'
Restore-Podcast '03_分散系.mp3' 10 'E92A23CC1DFB866EAB8DE1E20108752E07A10D34D5FA163C7AC1F58D5DC80F65'
~~~
