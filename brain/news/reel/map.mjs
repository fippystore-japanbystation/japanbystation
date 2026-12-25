import fs from 'fs';import {geoMercator,geoPath} from 'd3-geo';import {feature,mesh} from 'topojson-client';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-110m.json'));const f=feature(w,w.objects.countries);f.features=f.features.filter(d=>d.id!=='010');
const p=geoMercator().rotate([-192,0]).scale(1080/6.283*1.36).translate([540,560]).clipExtent([[0,30],[1080,930]]);const P=geoPath(p).digits(1);
const src=[['美國',-100,39],['澳洲',134,-25],['加拿大',-105,57],['巴西',-52,-12],['印度',78,21]].map(a=>[a[0],...p([a[1],a[2]]).map(Math.round),0]);
const T=JSON.parse(fs.readFileSync('../timing0.json'));T.seg[7].cap[4]=58.25;T.map={land:P(f),cn:P(f.features.find(d=>d.id==='156')),bor:P(mesh(w,w.objects.countries,(a,b)=>a!==b))};
T.proj={cn:p([104,35]).map(Math.round),us:src[0].slice(1,3),src};fs.writeFileSync('timing.json',JSON.stringify(T));console.log(T.proj,T.end)
