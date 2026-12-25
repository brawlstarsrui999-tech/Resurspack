"""Run in Resurspack with the RPGPlugin repository in the adjacent directory."""
from pathlib import Path
from hashlib import sha1
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
path=Path('TwixRPG-Full.zip')
with ZipFile(path) as old:
    files={f:old.read(f) for f in old.namelist()}
with ZipFile('../RPGPlugin/TwixRPG-1.21.11.zip') as source:
    for name in source.namelist():
        if name.startswith('assets/twixrpg/'):
            files[name]=source.read(name)
tmp=path.with_suffix('.tmp')
with ZipFile(tmp,'w') as out:
    for name,data in files.items():
        out.writestr(ZipInfo(name),data,compress_type=ZIP_DEFLATED)
with ZipFile(tmp) as check:
    assert check.testzip() is None
tmp.replace(path)
print(sha1(path.read_bytes()).hexdigest())
