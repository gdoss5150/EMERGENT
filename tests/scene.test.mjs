import test from 'node:test';
import assert from 'node:assert/strict';
import { compileScene } from '../frontend/src/scene.mjs';

const scene = {
  character: {sex: 'woman', skinTone: 'olive', hairStyle: 'box_braids'},
  clothing: ['denim jacket'], fx: ['mist'], rims: {name: 'chrome'},
  lens: '85mm', camera: 'leica_sl2', mood: 'dramatic', angle: 'low_angle',
  lighting: 'key_light', ratio: '1:1'
};
test('incomplete selections clear stale results', () => {
  assert.equal(compileScene({...scene, character: {}}), '');
});
test('manual controls affect output and rims require a vehicle', () => {
  const prompt = compileScene(scene);
  for (const part of ['85mm','1:1','dramatic','box braids','mist','denim jacket']) {
    assert.ok(prompt.includes(part));
  }
  assert.doesNotMatch(prompt, /chrome|undefined|_/);
  assert.match(compileScene({...scene, vehicle:{name:'sedan'}}), /sedan with chrome wheels/);
});
