import assert from 'node:assert/strict'
import test from 'node:test'
import { calculateOrder, credentials, InputError, searchCatalog } from '../../server/domain.js'

test('поиск по части названия учитывает пробелы и регистр', () => {
  assert.deepEqual(searchCatalog('  ВКУСНЫЙ ').map(product => product.id), [2])
})
test('поиск по исполнителю возвращает четыре пластинки', () => {
  assert.equal(searchCatalog('Бруно').length, 4)
})
test('фильтр оставляет переиздание', () => {
  assert.deepEqual(searchCatalog('', 'reissue').map(product => product.id), [3])
})
test('несовпадающий запрос возвращает пустой список', () => {
  assert.deepEqual(searchCatalog('кассета'), [])
})
test('сумма рассчитывается по справочным ценам', () => {
  const { total, items } = calculateOrder([
    { productId: 2, quantity: 2, unitPrice: 1 },
    { productId: 3, quantity: 1 }
  ])
  assert.equal(total, 14_200)
  assert.equal(items[0].unitPrice, 4500)
})
test('дубликаты объединяются до предельного количества', () => {
  const { total, items } = calculateOrder([{ productId: 2, quantity: 7 }, { productId: 2, quantity: 3 }])
  assert.equal(total, 45_000)
  assert.equal(items.length, 1)
  assert.equal(items[0].quantity, 10)
})
test('суммарное количество выше десяти отклоняется', () => {
  assert.throws(() => calculateOrder([{ productId: 2, quantity: 10 }, { productId: 2, quantity: 1 }]), InputError)
})
for (const [label, items] of [
  ['пустая корзина', []], ['отсутствующая корзина', undefined], ['неизвестный товар', [{ productId: 99, quantity: 1 }]],
  ['нулевое количество', [{ productId: 2, quantity: 0 }]], ['дробное количество', [{ productId: 2, quantity: 1.5 }]]
]) {
  test(`${label} отклоняется`, () => assert.throws(() => calculateOrder(items), InputError))
}
test('при регистрации нормализуются имя и email', () => {
  assert.deepEqual(credentials({ name: ' Илья ', email: ' I@Example.test ', password: 'abcdef' }, true),
    { name: 'Илья', email: 'i@example.test', password: 'abcdef' })
})
test('некорректный адрес отклоняется', () => {
  assert.throws(() => credentials({ email: 'example.test', password: 'abcdef' }), /email/)
})
test('короткий пароль отклоняется', () => {
  assert.throws(() => credentials({ email: 'i@example.test', password: 'abcde' }), /Пароль/)
})
test('имя обязательно при регистрации', () => {
  assert.throws(() => credentials({ email: 'i@example.test', password: 'abcdef' }, true), /имя/)
})
