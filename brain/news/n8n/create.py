import json,sys
R=lambda n:open(n).read()
Q='https://raw.githubusercontent.com/fippystore-japanbystation/japanbystation/studio/brain/news/queue.json'
full={"response":{"response":{"fullResponse":True,"neverError":True}}}
def http(i,name,x,p,cred=True):
    n={"id":i,"name":name,"type":"n8n-nodes-base.httpRequest","typeVersion":4.2,"position":[x,0],"parameters":p}
    if cred:
        p.update(authentication="predefinedCredentialType",nodeCredentialType="facebookGraphApi"); n["credentials"]={"facebookGraphApi":{"id":"__CRED__","name":"誰賺誰賠 Page token"}}; n["onError"]="continueRegularOutput"
    return n
code=lambda i,n,x,f,y=0:{"id":i,"name":n,"type":"n8n-nodes-base.code","typeVersion":2,"position":[x,y],"parameters":{"jsCode":R(f)}}
L=lambda t:{"main":[[{"node":t,"type":"main","index":0}]]}
wf={"name":"誰賺誰賠 · Facebook 發文（獨立，與 JBS 無關）","active":False,"settings":{"executionOrder":"v1","timezone":"Asia/Kuala_Lumpur","executionTimeout":600},
"nodes":[{"id":"w1","name":"Every 5 minutes","type":"n8n-nodes-base.scheduleTrigger","typeVersion":1.2,"position":[0,0],"parameters":{"rule":{"interval":[{"field":"minutes","minutesInterval":5}]}}},
http("w2","Queue",220,{"url":"="+Q+"?t={{ Date.now() }}","options":{"response":{"response":{"responseFormat":"text"}},"timeout":30000}},False),
code("w3","Pick",440,"pick.js"),
http("w4","Page",660,{"url":"https://graph.facebook.com/v25.0/me?fields=id,name,scheduled_posts.limit(50){id,message},posts.limit(25){id,message}","options":{**full,"timeout":60000}}),
code("w5","Guard",880,"guard.js"),
http("w6","Post",1100,{"method":"POST","url":"={{ $json.url }}","sendBody":True,"contentType":"form-urlencoded","specifyBody":"string","body":"={{ $json.body }}","options":{**full,"timeout":290000}}),
code("w7","Save",1320,"save.js"),
{"id":"w10","name":"Cover?","type":"n8n-nodes-base.if","typeVersion":2,"position":[990,-160],"parameters":{"conditions":{"options":{"caseSensitive":True,"leftValue":"","typeValidation":"loose"},"conditions":[{"id":"c1","leftValue":"={{ $json.thumb === true }}","rightValue":True,"operator":{"type":"boolean","operation":"true","singleValue":True}}],"combinator":"and"},"options":{}}},
http("w11","Get picture",1100-0,{"url":"={{ $json.media }}","options":{"response":{"response":{"responseFormat":"file"}},"timeout":60000}},False),
http("w12","Set cover",1210,{"method":"POST","url":"={{ $('Guard').first().json.url }}","sendBody":True,"contentType":"multipart-form-data","bodyParameters":{"parameters":[{"parameterType":"formData","name":"is_preferred","value":"true"},{"parameterType":"formBinaryData","name":"source","inputDataFieldName":"data"}]},"options":{**full,"timeout":120000}}),
{"id":"w8","name":"Status","type":"n8n-nodes-base.webhook","typeVersion":2,"position":[0,260],"webhookId":"wzwp-status","parameters":{"path":"wzwp-status","responseMode":"lastNode","options":{}}},
code("w9","Read state",220,"status.js",260)],
"connections":{"Every 5 minutes":L("Queue"),"Queue":L("Pick"),"Pick":L("Page"),"Page":L("Guard"),"Guard":L("Cover?"),"Cover?":{"main":[[{"node":"Get picture","type":"main","index":0}],[{"node":"Post","type":"main","index":0}]]},"Get picture":L("Set cover"),"Set cover":L("Save"),"Post":L("Save"),"Status":L("Read state")}}
for n in wf["nodes"]:
    if n["name"] in("Get picture","Set cover"): n["position"][1]=-320
json.dump(wf,open("workflow.json","w"),ensure_ascii=False)
print(len(json.dumps(wf,ensure_ascii=False)))
