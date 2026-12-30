import fs from 'fs';import {geoAzimuthalEqualArea,geoPath} from 'd3-geo';import {feature} from 'topojson-client';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));const f=feature(w,w.objects.countries).features.find(x=>x.properties.name=='Antarctica');
const p=geoAzimuthalEqualArea().rotate([0,90]).clipAngle(40).precision(.3);p.fitExtent([[30,30],[970,970]],f);p.precision(.3);
let d=geoPath(p).digits(1)(f);
const T=p([-107,-75.5]),M=p([5,-75]);fs.writeFileSync('ant.js','var ANT={d:"'+d+'",th:'+JSON.stringify(T)+',maud:'+JSON.stringify(M)+'};');console.log(d.length,T,M);
