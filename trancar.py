# uso: SENHA=... python3 trancar.py entrada.html saida.html
import os,sys,base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
N=1000000;s=os.urandom(16);iv=os.urandom(12)
k=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=s,iterations=N).derive(os.environ['SENHA'].encode())
c=AESGCM(k).encrypt(iv,open(sys.argv[1],'rb').read(),None);b=lambda x:base64.b64encode(x).decode()
T='''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Phantasy Luiz 2 - Banco Central</title>
<style>*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;padding:20px;background:#06262b;color:#fdf3dc;font:18px/1.5 system-ui,sans-serif}form{width:100%;max-width:360px;background:#0d3b42;border-top:5px solid #c62839;border-radius:8px;padding:24px}h1{margin:0 0 4px;font-size:26px;color:#ffbe4a}p{margin:0 0 18px}label{display:block;margin-bottom:6px}input,button{width:100%;font:inherit;padding:12px;border-radius:6px;border:2px solid #2a7a80}input{background:#062f35;color:#fff}button{margin-top:14px;background:#c62839;border-color:#c62839;color:#fff;font-weight:700;cursor:pointer}button:disabled{opacity:.6}:focus-visible{outline:3px solid #ffbe4a;outline-offset:2px}#m{min-height:27px;margin:12px 0 0;color:#ffd0a8}</style></head>
<body><form id="f"><h1>Phantasy Luiz 2</h1><p>Banco Central. Jogo protegido por senha.</p><label for="s">Senha</label><input id="s" type="password" autocomplete="current-password" autocapitalize="none" autocorrect="off" spellcheck="false" autofocus required><button id="b">Entrar</button><p id="m" role="status"></p></form>
<script type="text/plain" id="d">@C</script>
<script>
{const $=i=>document.getElementById(i),B=t=>{const a=atob(t),u=new Uint8Array(a.length);for(let i=0;i<a.length;i++)u[i]=a.charCodeAt(i);return u};
$('f').onsubmit=async e=>{e.preventDefault();const b=$('b'),m=$('m');if(!window.crypto||!crypto.subtle){m.textContent='Este navegador não consegue abrir o jogo por aqui. Use o endereço com https.';return}
b.disabled=true;m.textContent='Abrindo...';let h;
try{const k=await crypto.subtle.importKey('raw',new TextEncoder().encode($('s').value.trim()),'PBKDF2',false,['deriveKey']),a=await crypto.subtle.deriveKey({name:'PBKDF2',hash:'SHA-256',salt:B('@S'),iterations:@N},k,{name:'AES-GCM',length:256},false,['decrypt']);h=new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:B('@I')},a,B($('d').textContent)))}
catch(x){m.textContent='Senha incorreta. Tente de novo.';b.disabled=false;$('s').select();return}
document.open();document.write(h);document.close()}}
</script></body></html>
'''
open(sys.argv[2],'w',encoding='utf8').write(T.replace('@S',b(s)).replace('@I',b(iv)).replace('@N',str(N)).replace('@C',b(c)))
