import json,os,subprocess,sys,time,shutil,hashlib
from pathlib import Path
root=Path.cwd();run=Path((root/'local/verification/current-ui-run.txt').read_text().strip())
name=sys.argv[1];command=sys.argv[2:];folder=run/name;folder.mkdir(exist_ok=True)
(folder/'command.json').write_text(json.dumps(command,indent=2)+'\n')
(folder/'source-sha256.json').write_text(json.dumps({str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (root/'app/src').rglob('*') if p.is_file() and p.suffix in ('.kt','.xml','.java')},indent=2)+'\n')
# File timestamps can lag the system clock, so compare with a snapshot.
before={p:p.stat().st_mtime_ns for p in (root/'app/build').rglob('*') if p.is_file()}
started=time.time_ns()
env=dict(os.environ,ANDROID_SERIAL=os.environ['ANDROID_SERIAL'])
with (folder/'gradle.log').open('w') as log:
    result=subprocess.run(command,env=env,stdout=log,stderr=subprocess.STDOUT)
for part in ('test-results','outputs/androidTest-results/connected','reports'):
    source=root/'app/build'/part
    if source.exists():
        for p in source.rglob('*'):
            if p.is_file() and before.get(p)!=p.stat().st_mtime_ns and (p.suffix in ('.xml','.html','.txt') or p.name.startswith('logcat-')):
                target=folder/part/p.relative_to(source);target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
(folder/'result.json').write_text(json.dumps({'exitCode':result.returncode,'startedNs':started,'endedNs':time.time_ns()})+'\n')
print(str(folder), 'exit', result.returncode,flush=True)
sys.exit(result.returncode)
