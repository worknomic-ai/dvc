import os
import shutil
import yaml
import subprocess
from dvc.repo import Repo
from tests.basic_env import TestDvc

def dvc_run(*args):
    env = os.environ.copy()
    env["PYTHONPATH"] = ".:" + env.get("PYTHONPATH", "")
    return subprocess.run(["python3", "-m", "dvc"] + list(args), env=env, capture_output=True)

class TestWdirMd5(TestDvc):
    def test_portability(self):
        # Create a stage in the original repo
        with open("foo", "w") as f:
            f.write("foo")
        
        dvc_run("run", "-d", "foo", "-o", "bar", "cp foo bar")
        
        with open("bar.dvc", "r") as f:
            content = yaml.safe_load(f)
            md5_orig = content["md5"]
        
        # Move repo to a new location
        new_root = self.mkdtemp()
        shutil.rmtree(new_root)
        shutil.copytree(self._root_dir, new_root)
        
        # In the new location, check if MD5 remains the same
        os.chdir(new_root)
        new_dvc = Repo(".")
        stage = new_dvc.active_stages()[0]
        md5_moved = stage._compute_md5()
        
        self.assertEqual(md5_orig, md5_moved, "Stage MD5 should be portable")

    def test_implicit_explicit_wdir(self):
        with open("foo", "w") as f:
            f.write("foo")
            
        # Implicit wdir
        dvc_run("run", "-d", "foo", "-o", "bar", "cp foo bar", "-f", "--fname", "implicit.dvc")
        with open("implicit.dvc", "r") as f:
            md5_implicit = yaml.safe_load(f)["md5"]
            
        # Explicit wdir: .
        dvc_run("run", "-w", ".", "-d", "foo", "-o", "baz", "cp foo baz", "-f", "--fname", "explicit.dvc")
        with open("explicit.dvc", "r") as f:
            md5_explicit = yaml.safe_load(f)["md5"]
            
        self.assertEqual(md5_implicit, md5_explicit, "Implicit and explicit wdir: . should have same MD5")
