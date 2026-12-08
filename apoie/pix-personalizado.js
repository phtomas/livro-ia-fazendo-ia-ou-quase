"use strict";
const fixed=document.getElementById("pix-1").value;
function crc(s){let c=65535;for(const ch of s){c^=ch.charCodeAt(0)<<8;for(let i=0;i<8;i++)c=((c&32768)?(c<<1)^4129:c<<1)&65535;}return c.toString(16).toUpperCase().padStart(4,"0")}
function amount(s){const m=s.trim().match(/^(\d{1,10})(?:[,.](\d{1,2}))?$/);if(!m)throw Error("Informe um valor positivo, com até duas casas decimais, sem separador de milhar.");const v=String(Number(m[1]))+"."+(m[2]||"").padEnd(2,"0");if(Number(v)<=0)throw Error("O valor deve ser maior que zero.");return v}
function make(v){const p=fixed.slice(0,-4).replace("540550.00","54"+String(v.length).padStart(2,"0")+v);return p+crc(p)}
const form=document.getElementById("valor-form"),field=document.getElementById("valor-pix"),out=document.getElementById("pix-custom"),result=document.getElementById("custom-result"),qr=document.getElementById("qr-custom"),msg=document.getElementById("valor-status");
form.hidden=false;
function reset(){result.hidden=true;out.value="";qr.replaceChildren();msg.textContent="";document.getElementById("status-pix-custom").textContent="";}
field.addEventListener("input",reset);
form.addEventListener("submit",e=>{e.preventDefault();reset();try{const v=amount(field.value);const code=make(v);out.value=code;result.hidden=false;document.getElementById("custom-value").textContent="R$ "+v.replace(".",",");try{if(typeof QRCode!=="function")throw Error("QR unavailable");new QRCode(qr,{text:code,width:240,height:240,colorDark:"#000000",colorLight:"#ffffff",correctLevel:QRCode.CorrectLevel.M});}catch{qr.textContent="QR indisponível. Use o Pix Copia e Cola abaixo.";}msg.textContent="Código gerado. Confira o valor e o destinatário no banco.";}catch(err){msg.textContent=err.message;}});
