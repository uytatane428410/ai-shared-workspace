"""一時領域で実行。元ファイル・既存パートを上書きしない。"""
from pathlib import Path
from hashlib import sha256

out = Path("parts")
out.mkdir()
lines = ["# Issue #171 受け取り用（ローカル限定）", "",
         "各ファイルの .part001 から番号順にバイナリ連結し、下表のバイト数と SHA-256 を確認してください。",
         "PowerShell ではこのフォルダから次のコマンドで復元できます。", "",
         "```powershell",
         "foreach ($name in 'study.mp4','final.mp3') {",
         "  $stream = [IO.File]::Open((Join-Path $PWD $name), 'CreateNew')",
         "  try {",
         "    Get-ChildItem -File -Filter ($name + '.part???') | Sort-Object Name | ForEach-Object {",
         "      $bytes = [IO.File]::ReadAllBytes($_.FullName)",
         "      $stream.Write($bytes, 0, $bytes.Length)",
         "    }",
         "  } finally { $stream.Dispose() }",
         "  Get-FileHash -LiteralPath $name",
         "}", "```", "", "| ファイル | bytes | SHA-256 |", "|---|---:|---|"]
for name in ("study.mp4", "final.mp3"):
    data = Path(name).read_bytes()
    lines.append(f"| {name} | {len(data)} | {sha256(data).hexdigest()} |")
    for number, start in enumerate(range(0, len(data), 900000), 1):
        block = data[start:start + 900000]
        part = out / f"{name}.part{number:03}"
        part.write_bytes(block)
        lines.append(f"| {part.name} | {len(block)} | {sha256(block).hexdigest()} |")
    assert data == b"".join(p.read_bytes() for p in sorted(out.glob(name + ".part*")))
(out / "README.md").write_text("\n".join(lines) + "\n", encoding="utf8")
