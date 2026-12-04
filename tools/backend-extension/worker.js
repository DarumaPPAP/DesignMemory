let mode=null,result={state:"idle"};
async function prepare(){if(!(await chrome.runtime.getContexts({contextTypes:["OFFSCREEN_DOCUMENT"]})).length)await chrome.offscreen.createDocument({url:"offscreen.html",reasons:["USER_MEDIA"],justification:"Record authorized active public test tab locally"});return true}
function arm(v){if(!["mediarecorder","webcodecs"].includes(v))throw Error("invalid mode");mode=v;result={state:"armed"};return true}
chrome.action.onClicked.addListener(async tab=>{if(result.state!=="armed")return;try{if(tab.url!=="https://zenless.hoyoverse.com/ja-jp/main")throw Error("unexpected active tab");const id=await chrome.tabCapture.getMediaStreamId({targetTabId:tab.id});result=await chrome.runtime.sendMessage({target:"offscreen",op:"start",mode,id})}catch(e){result={state:"error",error:String(e)}}});
function status(){return result}
async function stopCapture(){return await chrome.runtime.sendMessage({target:"offscreen",op:"stop"})}
async function readCapture(offset,length){return await chrome.runtime.sendMessage({target:"offscreen",op:"read",offset,length})}
