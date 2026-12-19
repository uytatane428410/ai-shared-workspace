# デフォルトモデル19件の復元

PRの作成報告とサイズ・SHA-256が一致したローカルGitオブジェクトを使用。各パートは改行なしのASCII、最大900,000バイト。

このフォルダで次のPython 3コードを実行すると、新規フォルダ restored に復元します。既存の出力先があると停止します。

```python
from pathlib import Path
import base64, hashlib
out = Path("restored")
out.mkdir()
for line in Path("README.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("|#"):
        _, branch, path, size, sha, parts = line.strip("|").split("|")
        raw = base64.b64decode(b"".join(Path(p).read_bytes() for p in parts.split()), validate=True)
        if len(raw) != int(size) or hashlib.sha256(raw).hexdigest() != sha.lower():
            raise ValueError(path)
        (out / Path(path).name).write_bytes(raw)
```

|PR|原本ブランチ|原本パス|バイト数|SHA-256|パート一覧（連結順）|
|---|---|---|---:|---|---|
|#161|codex/issue-157-50457386434|03_完成/デフォルトモデル_心臓_受容体入り.blend|7561037|BD8CEDE6CA2FF705BDF59688BBAB880D9C0C3309B264BB6C050F1DC840905D12|デフォルトモデル_心臓_受容体入り.blend.b64.part01 デフォルトモデル_心臓_受容体入り.blend.b64.part02 デフォルトモデル_心臓_受容体入り.blend.b64.part03 デフォルトモデル_心臓_受容体入り.blend.b64.part04 デフォルトモデル_心臓_受容体入り.blend.b64.part05 デフォルトモデル_心臓_受容体入り.blend.b64.part06 デフォルトモデル_心臓_受容体入り.blend.b64.part07 デフォルトモデル_心臓_受容体入り.blend.b64.part08 デフォルトモデル_心臓_受容体入り.blend.b64.part09 デフォルトモデル_心臓_受容体入り.blend.b64.part10 デフォルトモデル_心臓_受容体入り.blend.b64.part11 デフォルトモデル_心臓_受容体入り.blend.b64.part12|
|#161|codex/issue-157-50457386434|03_完成/デフォルトモデル_腎臓_受容体入り.blend|5131113|8E27C1DE9CEF0AE5B9FFF4F8B2E9E4285BDD5E97D0150B41B7E2AE7847F5E000|デフォルトモデル_腎臓_受容体入り.blend.b64.part01 デフォルトモデル_腎臓_受容体入り.blend.b64.part02 デフォルトモデル_腎臓_受容体入り.blend.b64.part03 デフォルトモデル_腎臓_受容体入り.blend.b64.part04 デフォルトモデル_腎臓_受容体入り.blend.b64.part05 デフォルトモデル_腎臓_受容体入り.blend.b64.part06 デフォルトモデル_腎臓_受容体入り.blend.b64.part07 デフォルトモデル_腎臓_受容体入り.blend.b64.part08|
|#161|codex/issue-157-50457386434|03_完成/デフォルトモデル_細胞_受容体入り.blend|5218635|F0529913344C8D39C6AE4A5FD8DF994F6490974F334FE66FC1D492657243409C|デフォルトモデル_細胞_受容体入り.blend.b64.part01 デフォルトモデル_細胞_受容体入り.blend.b64.part02 デフォルトモデル_細胞_受容体入り.blend.b64.part03 デフォルトモデル_細胞_受容体入り.blend.b64.part04 デフォルトモデル_細胞_受容体入り.blend.b64.part05 デフォルトモデル_細胞_受容体入り.blend.b64.part06 デフォルトモデル_細胞_受容体入り.blend.b64.part07 デフォルトモデル_細胞_受容体入り.blend.b64.part08|
|#162|codex/issue-158-50457399261|03_完成/デフォルトモデル_血管.blend|1999754|B9A10D6ED6451E0195E02268AB78B6BEF48874F36FC5D53AE7F683EFDED6C523|デフォルトモデル_血管.blend.b64.part01 デフォルトモデル_血管.blend.b64.part02 デフォルトモデル_血管.blend.b64.part03|
|#162|codex/issue-158-50457399261|03_完成/デフォルトモデル_神経.blend|2326262|66E2A89B06F62E82D83E5DB812D8231E2609C000A100CB38CE94B81449716E28|デフォルトモデル_神経.blend.b64.part01 デフォルトモデル_神経.blend.b64.part02 デフォルトモデル_神経.blend.b64.part03 デフォルトモデル_神経.blend.b64.part04|
|#162|codex/issue-158-50457399261|03_完成/デフォルトモデル_リンパ系.blend|1715959|86662E4E08D4D2A48B5B8FC45C125050AC1B6C089E97E62AA0DB71FF0D47BC3C|デフォルトモデル_リンパ系.blend.b64.part01 デフォルトモデル_リンパ系.blend.b64.part02 デフォルトモデル_リンパ系.blend.b64.part03|
|#164|codex/issue-159-50457411576|03_完成/デフォルトモデル_胃.blend|698690|00B01073983B990F71EEFFE3C9BA45CAC79D8913C7DE852EE1E2AE5AC9FB2D90|デフォルトモデル_胃.blend.b64.part01 デフォルトモデル_胃.blend.b64.part02|
|#164|codex/issue-159-50457411576|03_完成/デフォルトモデル_甲状腺.blend|734069|BEC119C6915C0489E69AD8AAC7D8B2757737BC25EB0D3EA90FCC537953F433FD|デフォルトモデル_甲状腺.blend.b64.part01 デフォルトモデル_甲状腺.blend.b64.part02|
|#164|codex/issue-159-50457411576|03_完成/デフォルトモデル_生殖器.blend|1370121|F13C724E9B514D3C03EC8D70383AD43A8B0F45A74204DD2B7A4FC03A3D5D6C9A|デフォルトモデル_生殖器.blend.b64.part01 デフォルトモデル_生殖器.blend.b64.part02 デフォルトモデル_生殖器.blend.b64.part03|
|#164|codex/issue-159-50457411576|03_完成/デフォルトモデル_脳.blend|766445|4EB68ECA9491F50671A227B954290244F289475F3E6549ED8FE3513CC6AC0949|デフォルトモデル_脳.blend.b64.part01 デフォルトモデル_脳.blend.b64.part02|
|#164|codex/issue-159-50457411576|03_完成/デフォルトモデル_副腎.blend|676548|3F57A380CB3019AC9ED86F806101882E043713CD999AD10CFF8F8688551336EB|デフォルトモデル_副腎.blend.b64.part01 デフォルトモデル_副腎.blend.b64.part02|
|#165|codex/issue-160-50457418113|03_完成/デフォルトモデル_シグナル伝達.blend|7272206|497D2F2B8BA1ED4E9647F26AF119173D266C4A1934FABB50096998529061F9CE|デフォルトモデル_シグナル伝達.blend.b64.part01 デフォルトモデル_シグナル伝達.blend.b64.part02 デフォルトモデル_シグナル伝達.blend.b64.part03 デフォルトモデル_シグナル伝達.blend.b64.part04 デフォルトモデル_シグナル伝達.blend.b64.part05 デフォルトモデル_シグナル伝達.blend.b64.part06 デフォルトモデル_シグナル伝達.blend.b64.part07 デフォルトモデル_シグナル伝達.blend.b64.part08 デフォルトモデル_シグナル伝達.blend.b64.part09 デフォルトモデル_シグナル伝達.blend.b64.part10 デフォルトモデル_シグナル伝達.blend.b64.part11|
|#165|codex/issue-160-50457418113|03_完成/デフォルトモデル_血液血球.blend|6412238|973E1EEB4A57F1CF5529130DBF087CC4B408F0D62D6E84EC0F7D78131084B5BA|デフォルトモデル_血液血球.blend.b64.part01 デフォルトモデル_血液血球.blend.b64.part02 デフォルトモデル_血液血球.blend.b64.part03 デフォルトモデル_血液血球.blend.b64.part04 デフォルトモデル_血液血球.blend.b64.part05 デフォルトモデル_血液血球.blend.b64.part06 デフォルトモデル_血液血球.blend.b64.part07 デフォルトモデル_血液血球.blend.b64.part08 デフォルトモデル_血液血球.blend.b64.part09 デフォルトモデル_血液血球.blend.b64.part10|
|#167|codex/issue-163-50458566929|02_作業中/Issue163/デフォルトモデル_心臓_実構造入り.blend|8169553|2cd8d224c3acdc29098b447e9fa3aa03066c73492117f030d5dd7d78c8c4022e|デフォルトモデル_心臓_実構造入り.blend.b64.part01 デフォルトモデル_心臓_実構造入り.blend.b64.part02 デフォルトモデル_心臓_実構造入り.blend.b64.part03 デフォルトモデル_心臓_実構造入り.blend.b64.part04 デフォルトモデル_心臓_実構造入り.blend.b64.part05 デフォルトモデル_心臓_実構造入り.blend.b64.part06 デフォルトモデル_心臓_実構造入り.blend.b64.part07 デフォルトモデル_心臓_実構造入り.blend.b64.part08 デフォルトモデル_心臓_実構造入り.blend.b64.part09 デフォルトモデル_心臓_実構造入り.blend.b64.part10 デフォルトモデル_心臓_実構造入り.blend.b64.part11 デフォルトモデル_心臓_実構造入り.blend.b64.part12 デフォルトモデル_心臓_実構造入り.blend.b64.part13|
|#167|codex/issue-163-50458566929|02_作業中/Issue163/デフォルトモデル_腎臓_実構造入り.blend|5765931|5b6ec8a0e0d181ff474eb8b0e79ddaeeca050d3cbbea21fe002abbf28b9415e6|デフォルトモデル_腎臓_実構造入り.blend.b64.part01 デフォルトモデル_腎臓_実構造入り.blend.b64.part02 デフォルトモデル_腎臓_実構造入り.blend.b64.part03 デフォルトモデル_腎臓_実構造入り.blend.b64.part04 デフォルトモデル_腎臓_実構造入り.blend.b64.part05 デフォルトモデル_腎臓_実構造入り.blend.b64.part06 デフォルトモデル_腎臓_実構造入り.blend.b64.part07 デフォルトモデル_腎臓_実構造入り.blend.b64.part08 デフォルトモデル_腎臓_実構造入り.blend.b64.part09|
|#167|codex/issue-163-50458566929|02_作業中/Issue163/デフォルトモデル_細胞_実構造入り.blend|5404347|a8391338a3bcf34548460aeeba92c5dc850166a7bb15ed159b6f421991fee42e|デフォルトモデル_細胞_実構造入り.blend.b64.part01 デフォルトモデル_細胞_実構造入り.blend.b64.part02 デフォルトモデル_細胞_実構造入り.blend.b64.part03 デフォルトモデル_細胞_実構造入り.blend.b64.part04 デフォルトモデル_細胞_実構造入り.blend.b64.part05 デフォルトモデル_細胞_実構造入り.blend.b64.part06 デフォルトモデル_細胞_実構造入り.blend.b64.part07 デフォルトモデル_細胞_実構造入り.blend.b64.part08 デフォルトモデル_細胞_実構造入り.blend.b64.part09|
|#167|codex/issue-163-50458566929|02_作業中/Issue163/デフォルトモデル_神経_実構造入り.blend|3124214|9a0be559f9e9ed793fb5cdf1031aaf541fce3f7baf212b16a4d940455031755e|デフォルトモデル_神経_実構造入り.blend.b64.part01 デフォルトモデル_神経_実構造入り.blend.b64.part02 デフォルトモデル_神経_実構造入り.blend.b64.part03 デフォルトモデル_神経_実構造入り.blend.b64.part04 デフォルトモデル_神経_実構造入り.blend.b64.part05|
|#167|codex/issue-163-50458566929|02_作業中/Issue163/デフォルトモデル_血管_実構造入り.blend|2881028|7fb90343014c0b73a857e94cf6c9331ca1fd007de0b24c457d71af4a4c928f9c|デフォルトモデル_血管_実構造入り.blend.b64.part01 デフォルトモデル_血管_実構造入り.blend.b64.part02 デフォルトモデル_血管_実構造入り.blend.b64.part03 デフォルトモデル_血管_実構造入り.blend.b64.part04 デフォルトモデル_血管_実構造入り.blend.b64.part05|
|#167|codex/issue-163-50458566929|02_作業中/Issue163/デフォルトモデル_リンパ系_実構造入り.blend|2057695|03cf7f81d6d2219c3f91246a7ad0e05a4b450129213c45a4b641aff935de7888|デフォルトモデル_リンパ系_実構造入り.blend.b64.part01 デフォルトモデル_リンパ系_実構造入り.blend.b64.part02 デフォルトモデル_リンパ系_実構造入り.blend.b64.part03 デフォルトモデル_リンパ系_実構造入り.blend.b64.part04|

合計 115 パート。
