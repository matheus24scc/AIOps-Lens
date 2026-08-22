import argparse, json
from aiops_lens import core

def main(argv=None):
    p = argparse.ArgumentParser(prog="AIOps-Lens", description="Analisa logs e detecta anomalias.")
    p.add_argument("file")
    args = p.parse_args(argv)
    rep = core.analyze(args.file)
    print(json.dumps(rep, indent=2, ensure_ascii=False))
    return 0
