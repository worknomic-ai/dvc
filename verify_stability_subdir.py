import os
from dvc.stage import Stage

class MockRepo:
    root_dir = os.path.abspath(".")
    files_to_git_add = []

repo = MockRepo()

def test_stability_subdir():
    os.makedirs("subdir", exist_ok=True)
    path = os.path.abspath("subdir/test.dvc")
    wdir = os.path.abspath("subdir")
    
    stage = Stage(repo=repo, path=path, cmd="ls", wdir=wdir)
    d = stage.dumpd()
    print("d (subdir):", d)
    assert "wdir" not in d
    
    # Now if wdir is root but stage is in subdir
    wdir_root = os.path.abspath(".")
    stage2 = Stage(repo=repo, path=path, cmd="ls", wdir=wdir_root)
    d2 = stage2.dumpd()
    print("d2 (root from subdir):", d2)
    assert d2["wdir"] == ".."

if __name__ == "__main__":
    test_stability_subdir()
