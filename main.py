import os

ENTRY = """Dry Leather Sandalwood (Santal 33-inspired): 20g concentrate, 2:5:3; 10% = in DPG.
Kit: 0.1g scale, 50ml beaker, pipettes, glass rod, 30ml amber bottle, nitrile gloves.
TOP 4g: cardamom CO2 2g; violet leaf 10% 1g; orris butter 10% 1g.
HEART 10g: Australian sandalwood 5g; Virginia cedarwood 2g; Iso E Super 2g; cypriol (papyrus) 1g.
BASE 6g: ambroxan 10% 2g; ethylene brassylate musk 2g; rectified birch tar 10% 1g; labdanum 10% 1g.
Sum-check 4+10+6=20g; dilutions tame fierce materials.
Weigh base, heart, top into tared beaker, new pipette each; stir 2 min, seal 48h dark. Add 4g concentrate to 16g perfumer's alcohol (1:4, 20% EDP) in amber bottle; shake 30 sec; macerate 14 days cool/dark, shake 10 sec daily x7; rest 24h, decant off sediment.
Safety: flammable till dry; avoid eyes/broken skin. Patch-test 1 spray inside elbow; wait 24h; stop if itching/redness.
Tip: judge on cotton at 30 min.
Green-spiced opening, papyrus-creamy sandalwood heart, worn-leather clean-musk drydown."""


def main():
    data = ENTRY.encode("ascii")
    assert 1 <= len(data) <= 995, len(data)  # gate 1-1000 chars, assert gate-5
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
