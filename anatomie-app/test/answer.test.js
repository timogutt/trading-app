import { test } from 'node:test';
import assert from 'node:assert/strict';
import { normalize, isCorrect } from '../src/answer.js';

test('normalize retire accents, tirets, espaces en trop', () => {
  assert.equal(normalize('  Ventricule-Gauche '), 'ventricule gauche');
  assert.equal(normalize('Œsophage'), 'oesophage');
  assert.equal(normalize('Épithélium   simple'), 'epithelium simple');
});
test('isCorrect accepte alias, casse et espaces', () => {
  assert.equal(isCorrect('ventricule  gauche', ['Ventricule gauche']), true);
  assert.equal(isCorrect('VG', ['Ventricule gauche', 'VG']), true);
});
test('faute légère acceptée sur mot long seulement', () => {
  assert.equal(isCorrect('ventricul gauche', ['ventricule gauche']), true);
  assert.equal(isCorrect('os', ['ox']), false);
});
test('vide refusé', () => {
  assert.equal(isCorrect('', ['x']), false);
  assert.equal(isCorrect('   ', ['x']), false);
});
