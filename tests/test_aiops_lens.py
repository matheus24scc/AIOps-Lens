import os, tempfile
from aiops_lens import core

def test_counts():
    d = tempfile.mkdtemp(); p = os.path.join(d, "l.log")
    open(p, "w").write("INFO ok\nERROR boom\nERROR fail\nWARN maybe\n")
    rep = core.analyze(p)
    assert rep["error_count"] == 2
    assert rep["counts"]["ERROR"] == 2

def test_spike():
    d = tempfile.mkdtemp(); p = os.path.join(d, "l.log")
    open(p, "w").write("\n".join(["ERROR x"] * 5) + "\nINFO y\n")
    rep = core.analyze(p)
    assert rep["spike"] is True

def test_empty():
    d = tempfile.mkdtemp(); p = os.path.join(d, "l.log")
    open(p, "w").write("")
    rep = core.analyze(p)
    assert rep["lines"] == 0
