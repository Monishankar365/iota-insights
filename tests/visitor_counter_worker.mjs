import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {DatabaseSync} from 'node:sqlite';
import {handle, nextYearBoundary, knownBot} from '../backend/visitor-counter/worker.js';
const db = new DatabaseSync(':memory:');
db.exec(readFileSync(new URL('../backend/visitor-counter/migrations/0001_counter.sql', import.meta.url),'utf8'));
const env = {ENABLED:'true', ALLOWED_ORIGINS:'https://iotainsights.org', COUNTER_TIMEZONE:'America/Chicago',
 RATE_LIMITER:{limit:async()=>({success:true})},
 DB:{prepare(sql){return {sql,args:[],bind(...args){this.args=args;return this;}};},async batch(statements){
 db.exec('BEGIN');try {const results=statements.map(s=>({results:db.prepare(s.sql).all(...s.args)}));db.exec('COMMIT');return results;}catch(error){db.exec('ROLLBACK');throw error;}
 }}};
async function call(now,token='a'.repeat(64),path='/visit',extra={}) {
 const response=await handle(new Request('https://counter.example'+path,{method:path==='/visit'?'POST':'GET',headers:{Origin:'https://iotainsights.org','User-Agent':'Mozilla/5.0','Content-Type':'application/json',...extra},...(path==='/visit'?{body:JSON.stringify({token})}:{})}),env,now);
 return {status:response.status,data:response.status===204?null:await response.json()};
}
const dec=Date.parse('2027-01-01T05:59:00Z'), jan=dec+60000;
assert.equal((await call(dec,'', '/counts')).data.startedAt,null);
assert.equal((await call(dec)).data.currentCount,1);
assert.equal((await call(dec+1000)).data.currentCount,1);
const parallel=await Promise.all(Array.from({length:20},()=>call(dec+2000)));
assert(parallel.every(x=>x.data.currentCount===1));
const rollover=(await call(jan)).data;
assert.deepEqual([rollover.previousYear,rollover.currentYear,rollover.previousCount,rollover.currentCount],[2026,2027,1,0]);
assert.equal((await call(jan,'b'.repeat(64))).data.currentCount,1);
assert.equal((await call(jan+1800000,'b'.repeat(64))).data.currentCount,2);
assert.equal(nextYearBoundary(2026,'America/Chicago'),Date.parse('2027-01-01T06:00:00Z'));
assert.equal(nextYearBoundary(2026,'UTC'),Date.parse('2027-01-01T00:00:00Z'));
assert.equal((await call(jan,'bad')).status,400);
assert.equal((await call(jan,undefined,'/visit',{Origin:'https://evil.example'})).status,403);
assert.equal((await call(jan,undefined,'/visit',{'User-Agent':'Googlebot'})).status,204);
env.RATE_LIMITER.limit=async()=>({success:false});assert.equal((await call(jan)).status,429);
env.RATE_LIMITER.limit=async()=>({success:true});env.ENABLED='false';assert.equal((await call(jan)).status,503);env.ENABLED='true';
db.exec('DELETE FROM sessions');
assert.equal(db.prepare('SELECT SUM(visits) AS total FROM annual_counts').get().total,3);
const next=(await call(Date.parse('2028-01-01T06:00:00Z'),'','/counts')).data;
assert.deepEqual([next.previousCount,next.currentCount],[2,0]);
assert.equal(db.prepare('SELECT COUNT(*) AS n FROM annual_counts').get().n,2);
console.log('PASS: actual Worker JS + SQLite: atomic parallel deduplication, inactivity expiry, two annual rollovers, history retention, time zones, bot/origin/input/rate/disabled handling.');

assert.equal(knownBot({headers:new Headers({'User-Agent':'Mozilla/5.0'}),cf:{botManagement:{score:0}}}),false);
assert.equal(knownBot({headers:new Headers({'User-Agent':'Mozilla/5.0'}),cf:{botManagement:{score:1}}}),true);
