import json,os,subprocess,pathlib,urllib.request,urllib.parse,sys
from datetime import datetime, timezone
verification_root=pathlib.Path(__file__).resolve().parents[1]
root=verification_root/'runs'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
root.mkdir(parents=True,exist_ok=False)
adb=os.environ.get('ADB','adb')
pkg='com.aqaqeer.app.verification.creation.debug'
config_bytes=(verification_root/'credentials'/'telegram-test-config.local.json').read_bytes()
config=json.loads(config_bytes)
def adbcall(*args,**kwargs):
 return subprocess.run([adb,*args],check=True,**kwargs)
def api(method,values={}):
 req=urllib.request.Request('https://api.telegram.org/bot'+config['botToken']+'/'+method,data=urllib.parse.urlencode(values).encode())
 try:
  with urllib.request.urlopen(req,timeout=20) as response: result=json.load(response)
 except Exception as error: raise RuntimeError('Telegram cleanup request failed: '+type(error).__name__) from None
 if not result.get('ok'): raise RuntimeError('Telegram cleanup API failure')
 return result['result']
try:
 adbcall('shell','run-as',pkg,'mkdir','-p','no_backup',stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 adbcall('shell','run-as',pkg,'tee','no_backup/telegram-test-config.local.json',input=config_bytes,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 adbcall('shell','run-as',pkg,'chmod','600','no_backup/telegram-test-config.local.json',stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 with (root/'device-real-telegram.log').open('w') as log:
  adbcall('shell','am','instrument','-w','-e','class','com.aqaqeer.app.PharmacySharingInstrumentedTest#realTelegramCreatePublishExportJoinThenReplaceAndRefresh',pkg+'.test/androidx.test.runner.AndroidJUnitRunner',stdout=log,stderr=subprocess.STDOUT)
finally:
 errors=[]
 def attempt(label,step):
  try: return step()
  except Exception as error: errors.append(label+': '+type(error).__name__)
 def remove(name):
  adbcall('shell','run-as',pkg,'rm','-f',name,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 # Credentials leave the phone first, whatever Telegram does afterwards.
 attempt('remove phone credentials',lambda:remove('no_backup/telegram-test-config.local.json'))
 # The test wrapper records upload IDs; remove only those messages, and only its pin.
 record=attempt('read ownership record',lambda:subprocess.run([adb,'exec-out','run-as',pkg,'cat','no_backup/telegram-test-owned-message-ids.json'],capture_output=True))
 if record and record.returncode==0:
  before=len(errors)
  owned=attempt('parse ownership record',lambda:json.loads(record.stdout)) or []
  attempt('save ownership record',lambda:(root/'owned-telegram-message-ids.json').write_text(json.dumps(owned)))
  def unpin():
   pin=api('getChat',{'chat_id':config['chatId']}).get('pinned_message',{}).get('message_id')
   if pin in owned: api('unpinChatMessage',{'chat_id':config['chatId'],'message_id':pin})
  attempt('unpin',unpin)
  for message in owned:
   attempt('delete message',lambda message=message:api('deleteMessage',{'chat_id':config['chatId'],'message_id':message}))
  # Keep the phone record for a retry unless every step worked.
  if len(errors)==before:
   attempt('remove ownership record',lambda:remove('no_backup/telegram-test-owned-message-ids.json'))
   print('Removed '+str(len(owned))+' test-owned Telegram messages.')
 if errors: raise RuntimeError('Cleanup incomplete: '+'; '.join(errors))
print('Real integration log: '+str(root/'device-real-telegram.log'))
