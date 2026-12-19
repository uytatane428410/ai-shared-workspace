# 受容体入り臓器モデル（Issue #155）

原本の所在はIssue記載。ローカルGitから取得し、分割前と復元後のサイズ・SHA-256を照合済み。各パートは改行なしのASCIIで最大900,000バイト。

## 復元手順

このフォルダで以下をPython 3で実行します。臓器ごとに番号順に連結してBase64復号し、照合後に新規フォルダへ保存します。

```python
from pathlib import Path
import hashlib, base64
models = [
    ("肝臓", 6, 3950584, "39A095EF2334E1B839CD62B884F1A6FCC02C1D4724AA6C6760D7D8DA193B7FEE"),
    ("肺", 16, 10476271, "F8CEB33F641531F8602CB4CB96CC905C5F1C74F3EC0D8E55F68571F3D0726BB3"),
    ("脾臓", 3, 1506497, "040B013B7F0A89B44DF21B5A9728BC13DBA28C2AF8337D739B03D6BBBBFAE05B"),
    ("膵臓", 3, 1373713, "70B9CDACB5B1F1B379C7E379CB1FA490E32C1A1E35C29E335AA8C93B88465C22"),
    ("胸腺", 2, 962736, "1566D7426AC78DC679BBAC58BA41D996B6E0759D61F20127A63BE2F2E1B2D6A9"),
    ("小腸", 3, 1897253, "843060760BBE5DD76468701477FE062F8C93DB03E0A8BE741B1041797D000F11"),
    ("大腸", 3, 1625229, "4A177C3A37A97C7CD620A19011F0B7F34C28511E3B6DB881A3226FBDDF1E6500"),
    ("膀胱", 2, 768853, "656C9349D19DE0CCD2E6C1171D8CA2CA826A39249614113C9B8794578764A277"),
]
out = Path("復元")
out.mkdir()
for name, count, size, digest in models:
    parts = [Path(f"{name}.blend.b64.part{i:02}") for i in range(1, count + 1)]
    raw = base64.b64decode(b"".join(p.read_bytes() for p in parts), validate=True)
    if len(raw) != size or hashlib.sha256(raw).hexdigest().upper() != digest:
        raise ValueError(name)
    (out / f"デフォルトモデル_{name}_受容体入り.blend").write_bytes(raw)
    print(name, count, len(raw), "OK")
```

## 肝臓（6パート）

- ブランチ `codex/issue-148-50452731991`
- 原本 `02_作業中/Issue148/デフォルトモデル_肝臓_受容体入り.blend`
- 3,950,584 バイト
- SHA-256 `39A095EF2334E1B839CD62B884F1A6FCC02C1D4724AA6C6760D7D8DA193B7FEE`

- `肝臓.blend.b64.part01`
- `肝臓.blend.b64.part02`
- `肝臓.blend.b64.part03`
- `肝臓.blend.b64.part04`
- `肝臓.blend.b64.part05`
- `肝臓.blend.b64.part06`

## 肺（16パート）

- ブランチ `codex/issue-148-50452731991`
- 原本 `02_作業中/Issue148/デフォルトモデル_肺_受容体入り.blend`
- 10,476,271 バイト
- SHA-256 `F8CEB33F641531F8602CB4CB96CC905C5F1C74F3EC0D8E55F68571F3D0726BB3`

- `肺.blend.b64.part01`
- `肺.blend.b64.part02`
- `肺.blend.b64.part03`
- `肺.blend.b64.part04`
- `肺.blend.b64.part05`
- `肺.blend.b64.part06`
- `肺.blend.b64.part07`
- `肺.blend.b64.part08`
- `肺.blend.b64.part09`
- `肺.blend.b64.part10`
- `肺.blend.b64.part11`
- `肺.blend.b64.part12`
- `肺.blend.b64.part13`
- `肺.blend.b64.part14`
- `肺.blend.b64.part15`
- `肺.blend.b64.part16`

## 脾臓（3パート）

- ブランチ `codex/issue-149-50452826533`
- 原本 `03_完成/デフォルトモデル_脾臓_受容体入り.blend`
- 1,506,497 バイト
- SHA-256 `040B013B7F0A89B44DF21B5A9728BC13DBA28C2AF8337D739B03D6BBBBFAE05B`

- `脾臓.blend.b64.part01`
- `脾臓.blend.b64.part02`
- `脾臓.blend.b64.part03`

## 膵臓（3パート）

- ブランチ `codex/issue-149-50452826533`
- 原本 `03_完成/デフォルトモデル_膵臓_受容体入り.blend`
- 1,373,713 バイト
- SHA-256 `70B9CDACB5B1F1B379C7E379CB1FA490E32C1A1E35C29E335AA8C93B88465C22`

- `膵臓.blend.b64.part01`
- `膵臓.blend.b64.part02`
- `膵臓.blend.b64.part03`

## 胸腺（2パート）

- ブランチ `codex/issue-149-50452826533`
- 原本 `03_完成/デフォルトモデル_胸腺_受容体入り.blend`
- 962,736 バイト
- SHA-256 `1566D7426AC78DC679BBAC58BA41D996B6E0759D61F20127A63BE2F2E1B2D6A9`

- `胸腺.blend.b64.part01`
- `胸腺.blend.b64.part02`

## 小腸（3パート）

- ブランチ `codex/issue-153-50455600547`
- 原本 `03_完成/デフォルトモデル_小腸_受容体入り.blend`
- 1,897,253 バイト
- SHA-256 `843060760BBE5DD76468701477FE062F8C93DB03E0A8BE741B1041797D000F11`

- `小腸.blend.b64.part01`
- `小腸.blend.b64.part02`
- `小腸.blend.b64.part03`

## 大腸（3パート）

- ブランチ `codex/issue-153-50455600547`
- 原本 `03_完成/デフォルトモデル_大腸_受容体入り.blend`
- 1,625,229 バイト
- SHA-256 `4A177C3A37A97C7CD620A19011F0B7F34C28511E3B6DB881A3226FBDDF1E6500`

- `大腸.blend.b64.part01`
- `大腸.blend.b64.part02`
- `大腸.blend.b64.part03`

## 膀胱（2パート）

- ブランチ `codex/issue-153-50455600547`
- 原本 `03_完成/デフォルトモデル_膀胱_受容体入り.blend`
- 768,853 バイト
- SHA-256 `656C9349D19DE0CCD2E6C1171D8CA2CA826A39249614113C9B8794578764A277`

- `膀胱.blend.b64.part01`
- `膀胱.blend.b64.part02`
