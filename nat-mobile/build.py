import re,sys
src=open(sys.argv[1]).read(); out=sys.argv[2]
xdc=re.search(r'<x-dc>(.*)</x-dc>',src,re.S).group(1)
helmet=re.search(r'<helmet>(.*?)</helmet>',xdc,re.S).group(1)
tpl=xdc.replace('<helmet>'+helmet+'</helmet>','').strip()
# fill the phone screen instead of a fixed 390x844 frame
tpl=re.sub(r'width: \d+px; height: 844px;','width: 100%; min-width: 360px; max-width: 480px; margin: 0 auto; height: 100vh; height: 100dvh;',tpl,count=1)
code=re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>',src,re.S).group(1)
runtime=r'''
(function(){
var HOLE=/\{\{\s*([\w.$]+)\s*\}\}/g, ONE=/^\{\{\s*([\w.$]+)\s*\}\}$/;
var BOOL={disabled:1,checked:1,hidden:1,readonly:1,selected:1};
function look(path,scope){var p=path.split('.'),v=(p[0] in scope)?scope[p[0]]:undefined;
 if(p[0]==='true')return true;if(p[0]==='false')return false;
 for(var i=1;i<p.length&&v!=null;i++)v=v[p[i]];return v;}
function expand(node,scope,outArr){
 if(node.nodeType===3){var t=node.data.replace(HOLE,function(_,k){var v=look(k,scope);return v==null?'':String(v)});outArr.push(document.createTextNode(t));return;}
 if(node.nodeType!==1)return;
 var tag=node.localName;
 if(tag==='sc-if'){var m=(node.getAttribute('value')||'').match(ONE);if(m&&look(m[1],scope))kids(node,scope,outArr);return;}
 if(tag==='sc-for'){var m2=(node.getAttribute('list')||'').match(ONE),as=node.getAttribute('as')||'item',list=m2?look(m2[1],scope):[];
  (list||[]).forEach(function(it,i){var s=Object.create(scope);s[as]=it;s.$index=i;kids(node,s,outArr)});return;}
 var el=node.cloneNode(false);el.__ev={};
 Array.prototype.slice.call(node.attributes).forEach(function(a){
  var n=a.name;if(n.indexOf('hint-')===0){el.removeAttribute(n);return;}
  if(a.value.indexOf('{{')<0)return;
  var one=a.value.match(ONE);
  if(/^on[a-z]+$/i.test(n)){el.removeAttribute(n);var f=one&&look(one[1],scope);if(typeof f==='function'){var ev=n.slice(2).toLowerCase();if(ev==='change'&&/^(input|textarea)$/i.test(tag))ev='input';el.__ev[ev]=f;}return;}
  if(one){var v=look(one[1],scope);
   if(BOOL[n.toLowerCase()]){if(v)el.setAttribute(n,'');else el.removeAttribute(n);return;}
   if(v==null||v===false&&n.indexOf('aria-')!==0){el.removeAttribute(n);return;}
   el.setAttribute(n,String(v));if(n==='value'){el.__val=String(v);if(/^textarea$/i.test(tag))el.textContent=String(v);}return;}
  el.setAttribute(n,a.value.replace(HOLE,function(_,k){var v=look(k,scope);return v==null?'':String(v)}));
 });
 var c=[];kids(node,scope,c);c.forEach(function(x){el.appendChild(x)});outArr.push(el);
}
function kids(node,scope,outArr){var src=node.localName==='template'?node.content:node;Array.prototype.forEach.call(src.childNodes,function(ch){expand(ch,scope,outArr)});}
function bind(el){if(el.nodeType!==1)return;el.__live=el.__live||{};
 Object.keys(el.__ev||{}).forEach(function(t){if(!el.__live[t]){el.__live[t]=1;el.addEventListener(t,function(e){var f=el.__ev[t];if(f)f(e)})}});
 Array.prototype.forEach.call(el.childNodes,bind);}
function patchKids(a,list){
 var old=Array.prototype.slice.call(a.childNodes);
 for(var i=0;i<Math.max(old.length,list.length);i++){
  var o=old[i],n=list[i];
  if(!n){a.removeChild(o);continue;}
  if(!o){a.appendChild(n);bind(n);continue;}
  patch(o,n);
 }}
function patch(o,n){
 if(o.nodeType!==n.nodeType||o.nodeName!==n.nodeName){o.parentNode.replaceChild(n,o);bind(n);return;}
 if(o.nodeType===3){if(o.data!==n.data)o.data=n.data;return;}
 if(o.nodeType!==1)return;
 Array.prototype.slice.call(o.attributes).forEach(function(a){if(!n.hasAttribute(a.name))o.removeAttribute(a.name)});
 Array.prototype.forEach.call(n.attributes,function(a){if(o.getAttribute(a.name)!==a.value)o.setAttribute(a.name,a.value)});
 if(n.__val!==undefined&&o.value!==n.__val)o.value=n.__val;
 o.__ev=n.__ev;bind(o);
 patchKids(o,Array.prototype.slice.call(n.childNodes));
}
var comp,queued=false,app=document.getElementById('app'),tpl=document.getElementById('tpl');
function render(){queued=false;var vals=comp.renderVals(),scope=Object.assign(Object.create(null),vals),out=[];kids(tpl,scope,out);
 out=out.filter(function(x){return !(x.nodeType===3&&!x.data.trim())});patchKids(app,out);}
window.DCLogic=function(props){this.props=props||{};this.state={};};
DCLogic.prototype.setState=function(p){if(typeof p==='function')p=p(this.state);Object.assign(this.state,p);if(!queued){queued=true;requestAnimationFrame(render);}};
window.__mount=function(C){comp=new C({});render();if(comp.componentDidMount)comp.componentDidMount();};
})();
'''
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="theme-color" content="#FFFFFF">
<title>NAT · Question screen</title>
{helmet.strip()}
<style>html,body{{height:100%;background:#FFFFFF;overscroll-behavior:none}}#app{{min-height:100%}}</style>
</head>
<body>
<div id="app"></div>
<template id="tpl">
{tpl}
</template>
<script>{runtime}</script>
<script>
{code}
__mount(Component);
// Prototype nav: tap the logo to go back to the screen list
document.addEventListener('click',function(e){{if(e.target.closest&&e.target.closest('[aria-label="Brightpath logo"]'))location.href='../';}});
</script>
</body>
</html>
'''
open(out,'w').write(html); print("wrote",out,len(html))
