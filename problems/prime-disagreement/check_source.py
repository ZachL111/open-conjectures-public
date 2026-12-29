"""Check the upstream challenge's file identity and the paper's source locations."""
from hashlib import sha256
from pathlib import Path
import sys

DIGEST = "7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d"
ANCHORS = {
    9804: "structure Datum", 9894: "def LanglandsGroup", 9974: "abbrev Emb",
    22927: "structure IsInduction", 22988: "abbrev Grp", 23055: "abbrev Rep",
    23063: "def mat", 23082: "structure Bijection", 23095: "def Extensions",
    23109: "def Characters", 23120: "structure OverField",
    23132: "def MainClauses.ArithmeticGeometry.GlobalCorrespondence",
    23218: "def MainClauses.ArithmeticGeometry.WeilDeligneParameters",
    25347: "def HasLogarithmicMean", 25404: "def family",
    25417: "structure Distribution", 25419: "logarithmic", 25425: "def Chebotarev",
    25450: "structure Sums", 25452: "satake", 25454: "joint",
    25502: "def IsComponents", 25526: "structure IsField", 25541: "def OverField",
    37650: "theorem cusp_forms_equiv_irreducible_representations",
    37664: "theorem riemann_hypothesis_automorphic_and_sato_tate",
    37668: "MainClauses.ArithmeticGeometry.Name.OverField",
}


def check(path):
    raw = path.read_bytes()
    digest = sha256(raw).hexdigest()
    if digest != DIGEST:
        raise SystemExit(f"File differs from the pinned challenge. Observed SHA-256 {digest}")
    lines = raw.decode("utf-8").splitlines()
    for n, phrase in ANCHORS.items():
        if phrase not in lines[n-1]:
            raise SystemExit(f"Expected {phrase} at line {n}")
    print(f"Verified SHA-256 {digest} and {len(ANCHORS)} source locations.")
    print("This is a text check only. It does not invoke Lean or validate the interpretation.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 check_source.py path/to/Challenge.lean")
    check(Path(sys.argv[1]))

