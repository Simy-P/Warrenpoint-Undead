
 if(!window.WebGLRenderingContext)document.getElementById('load').textContent='Open this game in Safari with WebGL enabled.';
 window.addEventListener('error',function(e){
 const el=document.getElementById('load');
 const status=document.getElementById('townStatus');
 if(el&&e.message&&(!el.hidden||status&&!status.hidden)){
   el.hidden=false;el.textContent='Game could not start. '+e.message;
 }
 });
 