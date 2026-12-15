// Runs the pure text and formatting helpers from the actual demo, without network access.
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const assert = require('node:assert/strict');
const html = readFileSync(join(__dirname,'docs/index.html'),'utf8');
const source = html.split('// Helpers shared with the offline tests.')[1].split('// End of pure helpers.')[0];
const { examples, getLocal, formatNote } = new Function(source+'\nreturn {examples, getLocal, formatNote};')();
const cases = [
 [examples.english, 'left wrist','about 3 days ago','stayed the same'],
 [examples.hinglish, 'haath','5 din se','dheere dheere badh raha hai'],
 ['My right hand has a patch since yesterday. It is not spreading.', 'right hand','since yesterday','is not spreading'],
 ['Kal se meri kalai par ek patch hai.', 'kalai','Kal se',''],
 ['I noticed a mark.', '', '', ''],
 ['An itchy spot on both elbows for two weeks.', 'both elbows','two weeks',''],
 ['Nothing to describe here.', '', '', ''],
 ['The spot is fading.', '', '', 'fading'],
 ['It began yesterday on my left forearm.', 'left forearm','yesterday','']
];
for (const [sourceText, location, duration, change] of cases){
  assert.deepEqual(getLocal(sourceText), {location, duration, change});
}
const note = formatNote('Local rules',examples.hinglish,['haath','6 din',''],'','What should I track?');
assert.match(note,/Time — 6 din/);
assert.match(note,/Change — Unspecified/);
assert.ok(note.includes(examples.hinglish));
assert.ok(note.includes('What should I track?'));
console.log(cases.length+' extraction cases and the text export check passed.');
