
 if(!window.WebGLRenderingContext)document.getElementById('load').textContent='Open this game in Safari with WebGL enabled.';
 window.addEventListener('error',function(e){
 const el=document.getElementById('load');
 if(el&&!el.hidden&&e.message)el.textContent='Game could not start. Reload in Safari. '+e.message;
 });
 