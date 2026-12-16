"""Página do ARA 146: azul-marinho, vidro, neon azul, balança-herói."""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 146 — Direitos Básicos</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Verdana,Geneva,sans-serif;
background:radial-gradient(900px 500px at 80% -10%,#123a7a 0,transparent 60%),
radial-gradient(700px 420px at 0 110%,#0a2a5e 0,transparent 55%),#050d1f;
color:#eaf2ff;min-height:100vh}
header{max-width:1080px;margin:0 auto;padding:26px 18px 0;display:flex;
justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap}
h1{margin:0;font-size:34px;letter-spacing:.5px}h1 span{color:#38bdf8}
.sub{color:#8fb3e8;margin:6px 0 0}
.pilulas{display:flex;gap:8px;flex-wrap:wrap}
.pilulas button{background:#ffffff14;border:1px solid #38bdf866;color:#cfe1ff;
border-radius:999px;padding:8px 14px;font:inherit;font-size:13px;cursor:pointer;
backdrop-filter:blur(8px)}
.pilulas button.ativo{background:#38bdf8;color:#04263b;font-weight:bold;
box-shadow:0 0 18px #38bdf888}
main{max-width:1080px;margin:0 auto;padding:18px;display:grid;
grid-template-columns:1.15fr .85fr;gap:16px}
@media(max-width:820px){main{grid-template-columns:1fr}}
.vidro{background:#ffffff0d;border:1px solid #ffffff22;border-radius:20px;
padding:20px;backdrop-filter:blur(14px);box-shadow:0 18px 40px #0007}
.heroi{text-align:center}
.balanca{width:min(420px,90%);margin:0 auto;display:block}
.viga{transform-origin:210px 62px;animation:balanca 5s ease-in-out infinite}
@keyframes balanca{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
.numero{font-size:64px;font-weight:bold;color:#38bdf8;line-height:1;
text-shadow:0 0 26px #38bdf866}
.rotulo{color:#8fb3e8;font-size:13px;text-transform:uppercase;letter-spacing:2px}
.cartao{background:#ffffff10;border:1px solid #38bdf844;border-radius:16px;
padding:14px 16px;margin:10px 0}
.cartao b{color:#7dd3fc}.prazo{float:right;background:#38bdf8;color:#04263b;
border-radius:999px;padding:2px 10px;font-weight:bold;font-size:13px}
.prazo.passou{background:#f87171;color:#3b0606}
label{display:block;font-size:13px;color:#8fb3e8;margin:12px 0 4px}
input,textarea{width:100%;background:#050d1fcc;border:1px solid #38bdf855;
border-radius:12px;color:#eaf2ff;padding:10px;font:inherit}
button.acao{margin-top:16px;background:linear-gradient(90deg,#0ea5e9,#38bdf8);
border:0;border-radius:999px;padding:12px 22px;font:inherit;font-weight:bold;
color:#04263b;cursor:pointer;box-shadow:0 0 22px #38bdf866}
.aviso{max-width:1080px;margin:0 auto 22px;padding:0 18px;color:#fbbf24;
font-size:13px}
li{margin:6px 0}.alerta{border-color:#fbbf2466}.alerta b{color:#fbbf24}
</style></head><body>
<header><div><h1>ARA 146 · <span>Direitos Básicos</span></h1>
<p class="sub">Cidadania, contratos e consumo consciente — 127.0.0.1:1460</p></div>
<nav class="pilulas" id="pilulas" aria-label="Cenários"></nav></header>
<main>
<section class="vidro heroi" aria-label="Balança dos direitos">
<svg class="balanca" viewBox="0 0 420 210" aria-hidden="true">
<rect x="202" y="46" width="16" height="128" rx="8" fill="#38bdf8"/>
<polygon points="160,190 260,190 236,168 184,168" fill="#0ea5e9"/>
<g class="viga">
<rect x="40" y="56" width="340" height="10" rx="5" fill="#7dd3fc"/>
<circle cx="210" cy="61" r="14" fill="#eaf2ff"/>
<g stroke="#8fb3e8" stroke-width="3">
<line x1="70" y1="62" x2="38" y2="118"/><line x1="70" y1="62" x2="102" y2="118"/>
<line x1="350" y1="62" x2="318" y2="118"/><line x1="350" y1="62" x2="382" y2="118"/></g>
<path d="M26 118 A44 44 0 0 0 114 118 Z" fill="#38bdf8" opacity=".85"/>
<path d="M306 118 A44 44 0 0 0 394 118 Z" fill="#38bdf8" opacity=".85"/>
</g></svg>
<div class="rotulo" id="rotulo-numero">dias desde o evento (demo)</div>
<div class="numero" id="numero">–</div>
<p id="resumo"></p>
<div id="direitos" style="text-align:left"></div>
</section>
<section class="vidro">
<h2 style="margin-top:0">Analise o seu caso</h2>
<label for="evento">Data do evento (compra, cobrança…)</label>
<input type="date" id="evento" value="2026-12-10">
<label for="referencia">Data de referência</label>
<input type="date" id="referencia" value="2026-12-16">
<label for="docs">Documentos que você já tem (um por linha)</label>
<textarea id="docs" rows="3">confirmação do pedido
nota fiscal ou recibo</textarea>
<label for="contrato">Trecho do contrato para passar a lupa (opcional)</label>
<textarea id="contrato" rows="3" placeholder="cole aqui uma cláusula…"></textarea>
<button class="acao" id="analisar">Pesar na balança</button>
<div id="resultado"></div>
</section>
</main>
<p class="aviso">⚖️ Conteúdo educacional, não é aconselhamento jurídico.
Para o seu caso concreto, procure o Procon, a Defensoria Pública ou um
advogado. Tudo roda local: nada sai da sua máquina.</p>
<script>
let cenario='compra-online';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function mostrar(d){
 document.getElementById('numero').textContent=d.dias_desde_evento;
 document.getElementById('resumo').textContent=d.titulo+' — '+d.resumo;
 document.getElementById('direitos').innerHTML=d.direitos.map(x=>
  '<div class="cartao">'+(x.dias_restantes===null?'':'<span class="prazo'+
  (x.dias_restantes<0?' passou':'')+'">'+(x.dias_restantes>=0?
  'restam '+x.dias_restantes+' dia(s)':'passou há '+(-x.dias_restantes)+
  ' dia(s)')+'</span>')+'<b>'+esc(x.titulo)+'</b><br>'+esc(x.descricao)+
  '<br><small>'+esc(x.base)+(x.data_limite?' · limite típico '+x.data_limite:'')+
  '</small></div>').join('');
 const r=document.getElementById('resultado');
 r.innerHTML='<h3>Próximos passos</h3><ol>'+d.passos.map(p=>'<li>'+esc(p)+
  '</li>').join('')+'</ol><p>Documentos: <b>'+d.prontidao_documentos_pct+
  '%</b> em mãos'+(d.documentos_faltando.length?' — falta: '+
  esc(d.documentos_faltando.join(', ')):' — tudo em mãos ✓')+'</p>'+
  '<p>Canais: '+esc(d.canais.join(' · '))+'</p>'+
  d.alertas_clausulas.map(a=>'<div class="cartao alerta"><b>🔎 '+
  esc(a.sinal)+'</b><br>'+esc(a.explicacao)+'</div>').join('');
}
async function analisar(){
 const corpo={cenario,data_evento:document.getElementById('evento').value,
  data_referencia:document.getElementById('referencia').value,
  documentos_em_maos:document.getElementById('docs').value.split('\\n')
   .map(s=>s.trim()).filter(Boolean),
  texto_contrato:document.getElementById('contrato').value};
 const r=await fetch('/api/analisar',{method:'POST',
  headers:{'content-type':'application/json'},body:JSON.stringify(corpo)});
 const d=await r.json();
 if(d.erro){document.getElementById('resultado').innerHTML=
  '<p>⚠️ '+esc(d.erro)+'</p>';return}
 mostrar(d);
}
fetch('/api/cenarios').then(r=>r.json()).then(lista=>{
 const nav=document.getElementById('pilulas');
 nav.innerHTML=lista.map(c=>'<button data-id="'+c.id+'"'+
  (c.id===cenario?' class="ativo"':'')+'>'+esc(c.titulo)+'</button>').join('');
 nav.querySelectorAll('button').forEach(b=>b.onclick=()=>{
  cenario=b.dataset.id;
  nav.querySelectorAll('button').forEach(x=>x.classList.toggle('ativo',x===b));
  analisar();});
});
document.getElementById('analisar').onclick=analisar;
fetch('/api/demo').then(r=>r.json()).then(mostrar);
</script></body></html>
"""
