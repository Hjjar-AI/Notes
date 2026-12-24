import argparse,hashlib,json,os,re,subprocess,time,uuid,xml.etree.ElementTree as ET
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--flavor',choices=['standard','demo'],required=True);p.add_argument('--method',action='append',required=True);p.add_argument('--label');p.add_argument('--skip-ui',action='store_true');a=p.parse_args()
root=Path.cwd();run=Path(Path('local/verification/current-acceptance-run.txt').read_text().strip());out=run/(a.label or a.flavor);out.mkdir(exist_ok=True)
serial=os.environ['ANDROID_SERIAL'];adbtool=os.environ.get('ADB','adb');package='com.aqaqeer.app.'+('demo.' if a.flavor=='demo' else '')+'verification.creation.debug';test=package+'.test';rid=uuid.uuid4().hex
owned=[];state={'runId':rid,'serial':serial,'methods':[],'artifacts':[],'previewPreserved':True};counter=Path('local/versioning/last-code.txt').read_bytes()
def adb(*args,check=True,binary=False,timeout=60):return subprocess.run([adbtool,'-s',serial,*args],capture_output=True,text=not binary,check=check,timeout=timeout)
def installed(pkg):return 'package:' in adb('shell','pm','path',pkg,check=False).stdout
def check(ok,message):
    # Not assert: python -O would remove the safety check.
    if not ok:raise RuntimeError(message)
def save():(out/'results.json').write_text(json.dumps(state,indent=2)+'\n')
save()
(out/'source-sha256.json').write_text(json.dumps({str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((root/'app/src').rglob('*')) if p.is_file()},indent=2)+'\n')
try:
    check(adb('get-state').stdout.strip()=='device','Device not ready')
    check(adb('shell','getprop','ro.kernel.qemu').stdout.strip()!='1','Physical phone required')
    check(not installed(package) and not installed(test),'Existing verification namespace: stop')
    apks=[Path(f'app/build/outputs/apk/{a.flavor}/debug/app-{a.flavor}-debug.apk'),Path(f'app/build/outputs/apk/androidTest/{a.flavor}/debug/app-{a.flavor}-debug-androidTest.apk')]
    for apk,pkg in zip(apks,[package,test]):
        metadata=subprocess.check_output([os.environ['ANDROID_HOME']+'/build-tools/36.0.0/aapt2','dump','badging',str(apk)],text=True)
        check("package: name='"+pkg+"'" in metadata,'APK package mismatch')
        state['artifacts'].append({'path':str(apk),'sha256':hashlib.sha256(apk.read_bytes()).hexdigest(),'bytes':apk.stat().st_size})
        adb('install','-t',str(apk),timeout=120);owned.append(pkg);state['ownedPackages']=owned.copy();save()
    for method in a.method:
        command=[adbtool,'-s',serial,'shell','am','instrument','-w','-r','-e','class','com.aqaqeer.app.'+method,'-e','acceptanceRun',rid,test+'/com.aqaqeer.app.SuiteRunner']
        name=method.replace('#','-');(out/(name+'-command.json')).write_text(json.dumps(command,indent=2)+'\n')
        start=time.monotonic()
        with (out/(name+'.log')).open('w') as log:result=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT,text=True,timeout=1800)
        output=(out/(name+'.log')).read_text()
        passed=result.returncode==0 and 'OK (1 test)' in output and 'FAILURES!!!' not in output
        state['methods'].append({'method':method,'passed':passed,'seconds':time.monotonic()-start})
        save();print(method+': '+str(passed),flush=True)
    listing=adb('shell','run-as',package,'ls','no_backup/acceptance-'+rid,check=False)
    if listing.returncode==0:
        for name in listing.stdout.splitlines():
            check(re.fullmatch(r'[a-zA-Z0-9_.-]+',name),'Unsafe evidence file name')
            data=adb('exec-out','run-as',package,'cat','no_backup/acceptance-'+rid+'/'+name,binary=True).stdout
            (out/name).write_bytes(data)
    if a.flavor=='demo' and not a.skip_ui:
        # Run the manual host review while this owned demo namespace is still installed.
        subprocess.run(['python3','local/verification/acceptance_ui_review.py',package,str(out)],check=True)
finally:
    state['cleanup']=[]
    for pkg in reversed(owned):
        adb('shell','am','force-stop',pkg,check=False);removed=adb('uninstall',pkg,check=False,timeout=120)
        state['cleanup'].append({'package':pkg,'absent':not installed(pkg),'exit':removed.returncode})
    state['counterUnchanged']=counter==Path('local/versioning/last-code.txt').read_bytes()
    (out/'results.json').write_text(json.dumps(state,indent=2)+'\n')
    suite=ET.Element('testsuite',name='Acceptance-'+a.flavor,tests=str(len(state['methods'])),failures=str(sum(not m['passed'] for m in state['methods'])))
    for m in state['methods']:
        node=ET.SubElement(suite,'testcase',classname=m['method'].split('#')[0],name=m['method'].split('#')[1],time=str(m['seconds']))
        if not m['passed']:ET.SubElement(node,'failure',message='See retained per-method log')
    ET.ElementTree(suite).write(out/'TEST-acceptance.xml',encoding='utf-8',xml_declaration=True)
check(all(m['passed'] for m in state['methods']) and all(c['absent'] for c in state['cleanup']) and state['counterUnchanged'],'Failed tests, cleanup or changed version counter')
