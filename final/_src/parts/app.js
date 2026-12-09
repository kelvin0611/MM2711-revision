(()=>{"use strict";
const get=(k,fallback)=>{try{return JSON.parse(localStorage.getItem(k)||'null')??fallback}catch{return fallback}},put=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};
const page=document.body.dataset.page||'index', progressKey='mm2711-study-progress-v1', progress=get(progressKey,{});
const validKeys=window.STUDY_TRACK_KEYS||[];
function showProgress(){const n=validKeys.filter(k=>progress[k]).length,total=validKeys.length;document.querySelectorAll('[data-progress-text]').forEach(el=>el.textContent=n+' / '+total+' sections');document.querySelectorAll('[data-progress-bar]').forEach(el=>el.style.width=(total?100*n/total:0)+'%')}
document.querySelectorAll('section[id]').forEach(s=>{if(s.closest('.no-track')||s.classList.contains('no-track'))return;const key=page+'#'+s.id;const lab=document.createElement('label');lab.className='section-done';const ck=document.createElement('input');ck.type='checkbox';ck.checked=!!progress[key];ck.addEventListener('change',()=>{progress[key]=ck.checked;put(progressKey,progress);showProgress()});lab.append(ck,document.createTextNode(' 溫完此部分'));const heading=s.querySelector(':scope > h2,:scope > h3');if(heading)heading.after(lab);else s.prepend(lab)});
showProgress();
const toc=document.querySelector('#toc-links');if(toc){document.querySelectorAll(document.body.dataset.layout==='topic'?'main > section.topic-part':'main section[id]').forEach(s=>{const h=s.querySelector(':scope > h2,:scope > h3');if(h){const a=document.createElement('a');a.href='#'+s.id;a.textContent=h.textContent.replace(/^\s+/,'').trim();toc.append(a)}})}
document.querySelectorAll('table').forEach(t=>{const heads=Array.from(t.querySelectorAll('thead tr:last-child th'));if(!heads.length){const first=t.querySelector('tr');if(first)heads.push(...first.querySelectorAll('th'))}if(heads.length)t.querySelectorAll('tr').forEach(row=>{Array.from(row.querySelectorAll(':scope > td')).forEach((td,i)=>{if(heads[i])td.dataset.label=heads[i].textContent.trim()})})});
const zoom=document.createElement('dialog');zoom.className='zoom';zoom.innerHTML='<div class="zoomhead"><span>原檔截圖 · 可用裝置放大</span><button type="button">關閉 ×</button></div><img alt="">';document.body.append(zoom);zoom.querySelector('button').onclick=()=>zoom.close();zoom.addEventListener('click',e=>{if(e.target===zoom)zoom.close()});
document.querySelectorAll('figure img').forEach(im=>{
  im.loading='lazy';
  im.decoding='async';
  const button=document.createElement('button');
  button.type='button';
  button.className='figure-zoom';
  button.setAttribute('aria-label','放大原圖：'+im.alt);
  im.before(button);
  button.append(im);
  button.addEventListener('click',()=>{
    const zi=zoom.querySelector('img');
    zi.src=im.currentSrc||im.src;
    zi.alt=im.alt;
    zoom.showModal();
  });
});
function openFragment(){
  const id=decodeURIComponent(location.hash.slice(1));
  if(!id)return;
  const target=document.getElementById(id);
  if(!target)return;
  for(let node=target;node;node=node.parentElement){
    if(node.tagName==='DETAILS')node.open=true;
  }
  requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
}
window.addEventListener('hashchange',openFragment);
window.addEventListener('DOMContentLoaded',openFragment);
const norm=s=>String(s??'').toLowerCase().trim().normalize('NFKC').replace(/[“”"'’‘]/g,'').replace(/\s+/g,' ').replace(/[.。]$/,'');
document.querySelectorAll('.fill[data-answer]').forEach((f,i)=>{const input=f.querySelector('input');if(!input)return;const correct=f.dataset.answer.split('|').map(norm);const feedback=f.querySelector('.feedback')||Object.assign(document.createElement('div'),{className:'feedback',hidden:true});if(!feedback.parentNode)f.append(feedback);const original=feedback.innerHTML||'';
const row=document.createElement('div');row.className='btnrow';for(const [name,act] of [['對答案','check'],['顯示答案','reveal'],['清除','reset']]){const b=document.createElement('button');b.type='button';b.textContent=name;b.addEventListener('click',()=>{if(act==='reset'){input.value='';f.classList.remove('correct','incorrect');feedback.hidden=true;return}let match=correct.includes(norm(input.value));f.classList.toggle('correct',act==='check'&&match);f.classList.toggle('incorrect',act==='check'&&!match);feedback.innerHTML=(act==='check'?(match?'✓ 正確！':'✗ 再試一次。 '):'參考答案： ')+ (act==='reveal'||match?' <strong></strong>':'')+(original?' '+original:'');const strong=feedback.querySelector('strong');if(strong)strong.textContent=f.dataset.answer.replaceAll('|',' / ');feedback.hidden=false});row.append(b)}f.append(row)});
let quizId=0;const covered=new Set();
const quizEls=[...document.querySelectorAll('.quiz')];document.querySelectorAll('section').forEach(s=>{if(!s.classList.contains('quiz')&&s.querySelector('.mcq')&&!s.querySelector('.quiz')&&!Array.from(s.children).some(c=>c.tagName==='SECTION'&&c.querySelector('.mcq')))quizEls.push(s)});
quizEls.forEach((quiz)=>{let qs=[...quiz.querySelectorAll('.mcq[data-answer]')].filter(q=>!covered.has(q));qs.forEach(q=>covered.add(q));if(!qs.length)return;const id=quiz.id||'quiz-'+(++quizId),storageKey='mm2711-mcq-'+page+'-'+id;let state=get(storageKey,{});let revealed=false;const tools=document.createElement('div');tools.className='quiztools';const score=document.createElement('span');score.className='quizscore';tools.append(score);const heading=quiz.querySelector(':scope > h2,:scope > h3');const buttons=[['顯示答案','reveal'],['清除重做','clear']];buttons.forEach(([label,act])=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.addEventListener('click',()=>{if(act==='clear'){state={};revealed=false;put(storageKey,state);qs.forEach((q,i)=>{q.querySelectorAll('input[type=radio]').forEach(r=>r.checked=false);paint(q,i,false)})}else{revealed=true;qs.forEach((q,i)=>paint(q,i,true))}refresh()});tools.append(b)});if(heading)heading.after(tools);else quiz.prepend(tools);
function paint(q,i,show){const ans=q.dataset.answer.trim().toUpperCase();const choose=q.querySelector('input:checked');const value=choose?choose.value.trim().toUpperCase():'';const feedback=q.querySelector('.feedback');q.classList.toggle('correct',!!choose&&value===ans);q.classList.toggle('incorrect',!!choose&&value!==ans);q.querySelectorAll('label').forEach(l=>{const r=l.querySelector('input[type=radio]');if(!r)return;l.classList.toggle('option-correct',(show||!!choose)&&r.value.trim().toUpperCase()===ans);l.classList.toggle('option-wrong',!!choose&&r.checked&&value!==ans)});if(feedback)feedback.hidden=!(show||choose)}
function refresh(){let answered=0,correct=0;qs.forEach(q=>{const pick=q.querySelector('input:checked');if(pick){answered++;if(pick.value.trim().toUpperCase()===q.dataset.answer.trim().toUpperCase())correct++}});score.textContent='答啱 '+correct+' / '+qs.length+' · 已答 '+answered}
qs.forEach((q,i)=>{q.querySelectorAll('input[type=radio]').forEach(r=>{r.name=page+'-'+id+'-'+i;r.checked=state[i]===r.value;r.addEventListener('change',()=>{state[i]=r.value;put(storageKey,state);paint(q,i,revealed);refresh()})});paint(q,i,false)});refresh()});
document.querySelectorAll('.mcq[data-answer]').forEach((q,i)=>{if(covered.has(q))return;q.querySelectorAll('input[type=radio]').forEach(r=>{r.name=page+'-solo-'+i;r.addEventListener('change',()=>{const fb=q.querySelector('.feedback');if(fb)fb.hidden=false;q.classList.toggle('correct',r.value.toUpperCase()===q.dataset.answer.toUpperCase());q.classList.toggle('incorrect',r.value.toUpperCase()!==q.dataset.answer.toUpperCase())})})});
const slideToggle=document.querySelector('#toggle-slides');if(slideToggle){const folds=[...document.querySelectorAll('.slide-fold')];slideToggle.addEventListener('click',()=>{const opening=folds.some(f=>!f.open);folds.forEach(f=>f.open=opening);slideToggle.textContent=opening?'收起全部原裝 Slides':'展開全部原裝 Slides'});}
const reset=document.querySelector('#reset-progress');if(reset)reset.addEventListener('click',()=>{if(confirm('清除所有網頁嘅溫習剔格？MCQ 紀錄不會清除。')){validKeys.forEach(k=>delete progress[k]);put(progressKey,progress);document.querySelectorAll('.section-done input').forEach(el=>el.checked=false);showProgress()}});
})();
