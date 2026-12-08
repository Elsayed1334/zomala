# -*- coding: utf-8 -*-
import json
from shared import *
d={"subjects":{k:{"ar":v[0],"en":v[1]} for k,v in OUT.items()},
   "qs":[{"s":k,"ar":q["a"],"en":q["e"],"o":q["o"],"c":q["c"],"x":q["x"],"ch":q.get("ch","")} for k,q in allq()]}
open('zomala-data.js','w',encoding='utf-8').write('window.ZDATA='+json.dumps(d,ensure_ascii=False)+';')
print('zomala-data.js:',len(d['qs']),'questions')
