# Issue #171 受け取り用（ローカル限定）

各ファイルの .part001 から番号順にバイナリ連結し、下表のバイト数と SHA-256 を確認してください。
PowerShell ではこのフォルダから次のコマンドで復元できます。

```powershell
foreach ($name in 'study.mp4','final.mp3') {
  $stream = [IO.File]::Open((Join-Path $PWD $name), 'CreateNew')
  try {
    Get-ChildItem -File -Filter ($name + '.part???') | Sort-Object Name | ForEach-Object {
      $bytes = [IO.File]::ReadAllBytes($_.FullName)
      $stream.Write($bytes, 0, $bytes.Length)
    }
  } finally { $stream.Dispose() }
  Get-FileHash -LiteralPath $name
}
```

| ファイル | bytes | SHA-256 |
|---|---:|---|
| study.mp4 | 18239715 | ae5bda5c016a627b7cb5b356cc67e5d6978b9b917b8e7e782e8ff08312313edf |
| study.mp4.part001 | 900000 | 55b9d0e797ccfd0d57004e4e5a5bec4f6c4b267bfb6c14413f2c8ee7f2a0a908 |
| study.mp4.part002 | 900000 | dfa1aeff8cbf3ad940b9871d06608ff728e5f824b48faeb9c97cd1bbf48c4882 |
| study.mp4.part003 | 900000 | 152adb5d705016de27fd4308937abb4f6dbe0349b0366962ffdacd5d9e7fcf16 |
| study.mp4.part004 | 900000 | 5d3e6a4a261d2c8f69f43ee98b0e359ae74b206ce3c3ccc7c037b004f4805488 |
| study.mp4.part005 | 900000 | 2c01b973b47f397868facebfa0546f3709e40472299141f3790521a2b6d51a7a |
| study.mp4.part006 | 900000 | e0123321d09b4fbb328010ec65495214ba778c08d6fb629189b7e004ecde0291 |
| study.mp4.part007 | 900000 | 32ce8f397d2a8d58257e958f9cd81ac96f27426b01dbbd1eca1ffd3cdb130019 |
| study.mp4.part008 | 900000 | 68058bde1c0b1dc1e43c4683f45744ce7248d8f884df2917dbfba59d0d126371 |
| study.mp4.part009 | 900000 | 7bb9e7bef53c5e72d9c411a46e397405c806bb918f34ebbd157f8a5c2fe4a0ba |
| study.mp4.part010 | 900000 | 1556a33c1d7fe3389810e466223f011c8861fe0447383453f60b7ca822eadd76 |
| study.mp4.part011 | 900000 | 5f6fdb12cfeb0a45ccc22f4a019448ba618f4c783754136b01b9fbc159545e65 |
| study.mp4.part012 | 900000 | d78c3ff9b026307f80cd0a6c6a632994158274581cc0a2ddab415e5dfbebc744 |
| study.mp4.part013 | 900000 | a3d80739a0220ed38680aea4af2286d1bf775674487f9840a2c1c4c9ebbda3b4 |
| study.mp4.part014 | 900000 | 53295d612dd3b0fda48a77367b2c7ec23cf3b3c94ea17878586d27158e4b4143 |
| study.mp4.part015 | 900000 | e1a55830ad9a7ea22894fa9384ed5e8fc1c486b910eb9fbeb7c490d85eaf40ac |
| study.mp4.part016 | 900000 | f2fa726a88d80426b029703acf8dfa10119fbaa4edf36a90ebfb6ad704cfdd61 |
| study.mp4.part017 | 900000 | 30b3a27c94fff6800ab246b6c3e1dbd4a96fb743894c63256693d7e07ed08daa |
| study.mp4.part018 | 900000 | 404f9fd8c9b1be6aa939373dc689a5fbf818898b320c1a00d58f4bb0ffe713b0 |
| study.mp4.part019 | 900000 | fc4ca0d2ae2290b7d8c3d91278a397aceb3dc447bc6fe79a08b1ee93b9256fc3 |
| study.mp4.part020 | 900000 | e65635591d713aaaa72b76d6ef3d99e7d499b0769e264aab3115a44ad54dce16 |
| study.mp4.part021 | 239715 | c1a1617f6666c3c8d679f9950d74cdd2235975a4a53c8fc885b1eae2c68d15f5 |
| final.mp3 | 5157549 | a8528f528e365b76d1792b0c0709d10974b6e5ebe8e4ce9937b5645728d845ae |
| final.mp3.part001 | 900000 | b1b49e8db7a5119c0e88d0034e06c25c9aa4348571a1857dfa668d6fbfc959b7 |
| final.mp3.part002 | 900000 | 5f26394b2bbea74b7ecdf2130f3e82e0881810534cda98610bb75edcc35ebf1b |
| final.mp3.part003 | 900000 | fc8b3fbc6eb677621f6fb3d558031983a4c8ea4febcbf449841318e7fcdb9a74 |
| final.mp3.part004 | 900000 | af255c5e2b379d00a68c7dfd998e6a20aa30b8c90812b899979923331a3cb1c6 |
| final.mp3.part005 | 900000 | ace7eac6f50eed848de57605beb20e049981553cd1b83c2d1d93a26fbab74849 |
| final.mp3.part006 | 657549 | 078b75218a1e6a4e6ff7d72b32aa73add6659193dc20d7de98bc5f88ced06297 |
