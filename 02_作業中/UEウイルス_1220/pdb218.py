"""Issue 218 未検証の中間版。旧版の作業ディレクトリで --preview または --encode を指定。"""
import hashlib
import sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import ImageDraw

root = Path(__file__).resolve().parents[2] / "01_入力/素材"
assets = {
    "1HVR": ("0100", "88ae65ea8ab9756b408a94ab02fe922c1d80a79e6226d796f2a565aea3c0dda6"),
    "1NN2": ("0099", "afb7be10607089662a783993c161bc25e57ffaec98d51c011059e776c2659f46"),
}

@lru_cache
def load(code):
    number, digest = assets[code]
    data = (root / "models" / (code + ".cif")).read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(code)
    ledger = (root / "台帳" / ("MAT-" + number + ".md")).read_text(encoding="utf-8-sig")
    credit = next(s for s in ledger.splitlines() if s.startswith("PDB " + code + " ") and "https://" in s)
    atoms = []
    for line in data.decode().splitlines():
        if line.startswith(("ATOM ", "HETATM ")):
            f = line.split()
            if f[5] == "XK2" or (f[8] != "." and f[2] != "H" and f[4] in (".", "A")):
                atoms.append((list(map(float, f[10:13])), f[6], f[5]))
    xyz = np.array([a[0] for a in atoms])
    xyz -= (xyz.max(0) + xyz.min(0)) / 2
    xyz *= 192 / np.linalg.norm(xyz, axis=1).max()
    return xyz, atoms, credit

def overlay(base, sec):
    im = base.draw(sec)
    d = ImageDraw.Draw(im)
    if sec >= 268:
        for j, code in enumerate(assets):
            y = 938 + j * 60
            credit = load(code)[2]
            size = 22
            while d.textlength(credit, font=base.font(size)) > 1770:
                size -= 1
            base.label(75, y, credit, size)
            base.label(75, y+27, "変更点　原本を保持し、座標の一部を抽出・回転・着色して球で表示", 20, base.cyan)
        return im
    if base.t[37] <= sec < base.t[41]:
        code, name = "1HVR", "HIV-1 プロテアーゼ ＋ XK2（金色）"
    elif base.t[43] <= sec < base.t[46]:
        code, name = "1NN2", "ノイラミニダーゼ（登録座標の一部）"
    else:
        return im
    xyz, atoms, _ = load(code)
    angle = sec * .42
    c, s = np.cos(angle), np.sin(angle)
    points = xyz @ np.array([[c,0,s],[0,1,0],[-s,0,c]])
    d.rounded_rectangle((982,119,1860,698), 22, base.navy, outline=base.cyan, width=2)
    base.label(1030,170,"PDB 実構造   /   " + code,34,base.cyan)
    base.label(1030,645,name,36)
    for i in points[:,2].argsort():
        x,y,z = points[i]
        _, chain, residue = atoms[i]
        rgb = (255,190,61) if residue == "XK2" else ((87,224,214) if chain == "A" else (135,160,255))
        color = tuple(int(k*(.72+.0014*z)) for k in rgb)
        x,y = 1420+x,402-y
        d.ellipse((x-8,y-8,x+8,y+8),color,outline="#173954")
        d.ellipse((x-5,y-5,x-1,y-1),tuple(min(255,k+42) for k in color))
    return im

if __name__ == "__main__":
    import types
    base = types.ModuleType("base")
    raw = Path('final216.py').read_bytes()
    if hashlib.sha256(raw).hexdigest() != '6517dacad62b49e6293c02855b685b10cd1427063121b33b4d6f65fc2d93ff8d':
        raise ValueError('final216.py')
    source = raw.decode('utf-8-sig')
    layout, encoder = source.split("if __name__=='__main__':")
    exec(layout.replace(",av,functools", ",functools"), vars(base))
    if len(base.a) != 62:
        raise ValueError("字幕数")
    if sys.argv[1:] == ["--preview"]:
        for sec in (35,155,178,273):
            overlay(base, sec).save(f"preview218_{sec}.jpg", quality=92)
    elif sys.argv[1:] == ["--encode"]:
        import av
        output = "pdb218_draft.mp4"
        if Path(output).exists():
            raise FileExistsError(output)
        env = dict(vars(base), av=av, draw=lambda sec: overlay(base, sec))
        exec("if True:" + encoder.replace("virus216.mp4", output), env)
    else:
        raise SystemExit("--preview / --encode")
