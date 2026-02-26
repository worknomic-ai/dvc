import os
from dvc.repo import Repo
from dvc.stage import Stage
import yaml

# Mock repo
class MockRepo:
    root_dir = os.path.abspath(".")
    files_to_git_add = []

repo = MockRepo()

def test_stability():
    path = os.path.abspath("test.dvc")
    wdir = os.path.abspath(".")
    
    # Case 1: No wdir in dumpd (legacy-like)
    stage1 = Stage(repo=repo, path=path, cmd="ls", wdir=wdir)
    d1 = stage1.dumpd()
    print("d1:", d1)
    assert "wdir" not in d1
    md5_1 = stage1._compute_md5()
    print("md5_1:", md5_1)
    
    # Case 2: Explicit wdir="."
    stage2 = Stage(repo=repo, path=path, cmd="ls", wdir=wdir)
    d2 = stage2.dumpd()
    print("d2:", d2)
    assert "wdir" not in d2
    md5_2 = stage2._compute_md5()
    print("md5_2:", md5_2)
    
    assert md5_1 == md5_2

if __name__ == "__main__":
    test_stability()
