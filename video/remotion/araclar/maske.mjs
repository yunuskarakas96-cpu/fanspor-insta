import fs from 'fs';import {feature} from 'topojson-client';
const land=feature(JSON.parse(fs.readFileSync('node_modules/world-atlas/land-10m.json')),'land');
const o=[];const g=land.type==='FeatureCollection'?land.features:[land];for(const f of g){const c=f.geometry;for(const p of (c.type==='Polygon'?[c.coordinates]:c.coordinates))o.push(p)}
fs.writeFileSync('kara.json',JSON.stringify(o));
