import json,os,re,subprocess,sys,time,uuid,xml.etree.ElementTree as ET
from pathlib import Path
pkg=sys.argv[1];out=Path(sys.argv[2])/'phone';out.mkdir(exist_ok=True);serial=os.environ['ANDROID_SERIAL'];tool=os.environ.get('ADB','adb');remote='/data/local/tmp/aqaqeer-acceptance-'+uuid.uuid4().hex+'.xml'
record={'captures':[],'spokenOutputVerified':False};saved={}
def adb(*args,check=True,binary=False):return subprocess.run([tool,'-s',serial,*args],check=check,capture_output=True,text=not binary,timeout=45)
def check(ok,message):
    # Not assert: python -O would remove the safety check.
    if not ok:raise RuntimeError(message)
def launch():
    adb('shell','cmd','statusbar','collapse',check=False)
    adb('shell','am','start','-W','-n',pkg+'/com.aqaqeer.app.MainActivity');time.sleep(1)
def tree():
    focus=adb('shell','dumpsys','window').stdout
    check(any(pkg in line for line in focus.splitlines() if 'mCurrentFocus=' in line),'Owned app must have focus before capture/input')
    adb('shell','uiautomator','dump',remote)
    return ET.fromstring(adb('shell','cat',remote).stdout)
def shot(name):
    root=tree();(out/(name+'.xml')).write_bytes(ET.tostring(root,encoding='utf-8'))
    data=adb('exec-out','screencap','-p',binary=True).stdout;check(data.startswith(b'\x89PNG'),'Invalid screenshot')
    (out/(name+'.png')).write_bytes(data)
    import struct
    w,h=struct.unpack('>II',data[16:24]);record['captures'].append({'name':name,'width':w,'height':h,'rotation':root.get('rotation')})
    return root,w,h
def tap_node(node):
    points=list(map(int,re.findall(r'\d+',node.get('bounds',''))));check(len(points)==4,'No bounds')
    adb('shell','input','tap',str((points[0]+points[2])//2),str((points[1]+points[3])//2));time.sleep(.5)
def tap_label(label):
    root=tree();matches=[n for n in root.iter('node') if label in n.get('text','') or label in n.get('content-desc','')]
    check(matches,'Missing label '+label);tap_node(matches[-1])
try:
    for key in ['font_scale','accelerometer_rotation','user_rotation']:saved[key]=adb('shell','settings','get','system',key).stdout.strip()
    record['settingsBefore']=saved.copy();launch()
    # Return from the test's Settings screen to Home without touching retained preview data.
    adb('shell','input','keyevent','4');time.sleep(.5);launch()
    adb('shell','settings','put','system','accelerometer_rotation','0');adb('shell','settings','put','system','user_rotation','0')
    def theme(label):
        tap_label('القائمة');tap_label('الإعدادات');tap_label('المظهر');tap_label(label)
        adb('shell','input','keyevent','4');time.sleep(.5)
    for appearance,label in [('light','فاتح'),('dark','داكن')]:
        adb('shell','settings','put','system','font_scale','1.0');time.sleep(.5);launch();theme(label)
        for scale in ['1.3','2.0']:
            adb('shell','settings','put','system','font_scale',scale);time.sleep(1);launch()
            _,w,h=shot(appearance+'-portrait-font-'+scale)
            if scale=='2.0':
                adb('shell','input','swipe',str(w//2),str(int(h*.8)),str(w//2),str(int(h*.3)),'400');time.sleep(.5)
                shot(appearance+'-medications-font-2.0')
                for _ in range(3):adb('shell','input','swipe',str(w//2),str(int(h*.3)),str(w//2),str(int(h*.85)),'300')

    adb('shell','settings','put','system','user_rotation','1');time.sleep(2);launch()
    root,w,h=shot('landscape-font-2.0');check(w>h and root.get('rotation') in ['1','3'],'Actual landscape rotation not established')
    adb('shell','settings','put','system','font_scale','1.3');time.sleep(1);launch()
    root=tree();fields=[n for n in root.iter('node') if n.get('class')=='android.widget.EditText']
    for attempt in range(4):
        if fields:break
        adb('shell','input','swipe',str(w//2),str(int(h*.8)),str(w//2),str(int(h*.3)),'350')
        root=tree();fields=[n for n in root.iter('node') if n.get('class')=='android.widget.EditText']
    check(fields,'Home search must be reachable');tap_node(fields[0])
    adb('shell','input','text','Paracetamol');time.sleep(1)
    ime=adb('shell','dumpsys','input_method').stdout
    record['keyboardVisible']=bool(re.search(r'(mInputShown|isInputViewShown)=true',ime))
    check(record['keyboardVisible'],'Actual keyboard was not shown')
    shot('landscape-search-keyboard');adb('shell','input','keyevent','4');time.sleep(.5)
    shot('landscape-search-after-keyboard')
    record['completed']=True
finally:
    if saved.get('user_rotation') not in [None,'null']:
        adb('shell','settings','put','system','accelerometer_rotation','0',check=False)
        adb('shell','settings','put','system','user_rotation',saved['user_rotation'],check=False)
        time.sleep(1)
    for key,value in saved.items():
        if value=='null':adb('shell','settings','delete','system',key,check=False)
        else:adb('shell','settings','put','system',key,value,check=False)
    record['settingsAfter']={key:adb('shell','settings','get','system',key).stdout.strip() for key in saved}
    record['settingsRestored']=saved==record['settingsAfter']
    adb('shell','rm','-f',remote,check=False);record['remoteXmlRemoved']=adb('shell','test','-e',remote,check=False).returncode!=0
    (out/'review.json').write_text(json.dumps(record,indent=2)+'\n')
