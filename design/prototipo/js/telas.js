// Desenha a tela a partir do <template id="tpl"> e liga os botões.

const tpl=document.getElementById('tpl');const app=document.getElementById('app');
function val(expr,scope){expr=expr.trim();if(expr==='true')return true;if(expr==='false')return false;
 let v=scope;for(const k of expr.split('.')){if(v==null)return undefined;v=v[k]}return v}
function sub(str,scope){return str.replace(/\{\{([^}]+)\}\}/g,(_,e)=>{const v=val(e,scope);return v==null?'':String(v)})}
function walk(node,scope){
 if(node.nodeType===3){node.textContent=sub(node.textContent,scope);return[node]}
 if(node.nodeType!==1)return[node];
 const tag=node.tagName.toLowerCase();
 if(tag==='sc-for'){const m=node.getAttribute('list').match(/\{\{([^}]+)\}\}/);const list=val(m[1],scope)||[];const as=node.getAttribute('as');const out=[];
  for(const item of list){const sc=Object.assign(Object.create(scope),{[as]:item});for(const c of [...node.childNodes])out.push(...walk(c.cloneNode(true),sc))}return out}
 if(tag==='sc-if'){const m=node.getAttribute('value').match(/\{\{([^}]+)\}\}/);if(!val(m[1],scope))return[];const out=[];for(const c of [...node.childNodes])out.push(...walk(c.cloneNode(true),scope));return out}
 for(const a of [...node.attributes]){const m=a.value.match(/^\{\{([^}]+)\}\}$/);
  if(/^on[A-Z]/.test(a.name)||/^on[a-z]+$/.test(a.name)&&m){const fn=m?val(m[1],scope):null;node.removeAttribute(a.name);if(typeof fn==='function')node.addEventListener(a.name.slice(2).toLowerCase(),fn);continue}
  if(a.value.includes('{{')){const v=m?val(m[1],scope):sub(a.value,scope);if(v===false||v==null)node.removeAttribute(a.name);else{node.setAttribute(a.name,v===true?'true':String(v));if(a.name==='value')node.value=String(v)}}}
 const kids=[...node.childNodes];for(const c of kids){const r=walk(c,scope);if(r.length!==1||r[0]!==c){for(const n of r)node.insertBefore(n,c);c.remove()}}
 return[node]}
function render(){const ae=document.activeElement;const fields=[...app.querySelectorAll('input,textarea')];const fi=fields.indexOf(ae);const sel=fi>=0?[ae.selectionStart,ae.selectionEnd]:null;
 const scope=comp.renderVals();const frag=tpl.content.cloneNode(true);const nodes=[];for(const c of [...frag.childNodes])nodes.push(...walk(c,scope));app.replaceChildren(...nodes);
 if(fi>=0){const f=app.querySelectorAll('input,textarea')[fi];if(f){f.focus();try{f.setSelectionRange(sel[0],sel[1])}catch(e){}}}}
render();
