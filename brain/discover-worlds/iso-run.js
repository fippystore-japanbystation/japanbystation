
var cur=0,st=performance.now(),auto=true,seen=true,first=true,still=matchMedia('(prefers-reduced-motion:reduce)').matches;
function set(n,u){cur=n;st=performance.now();first=false;if(u)auto=false;bt.forEach(function(b,i){b.setAttribute('aria-pressed',i==n)});cap.textContent=T[n];if(still)scene(n,DUR-1,false,0)}
function f(now){var e=(now-st)/1000;if(auto&&e>DUR){set(1-cur);e=0}scene(cur,e,first,now);if(seen)requestAnimationFrame(f)}
size();window.addEventListener('resize',function(){size();if(still)scene(cur,DUR-1,false,0)});bt.forEach(function(b,i){b.onclick=function(){set(i,1)}});
if(still)scene(0,DUR-1,false,0);else{requestAnimationFrame(f);if('IntersectionObserver' in window)new IntersectionObserver(function(L){var v=L[0].isIntersecting;if(v&&!seen){seen=true;requestAnimationFrame(f)}else seen=v}).observe(C)}
window.__room=function(n,e){auto=false;cur=n;first=false;st=performance.now()-e*1000;cap.textContent=T[n];bt.forEach(function(b,i){b.setAttribute('aria-pressed',i==n)})};
