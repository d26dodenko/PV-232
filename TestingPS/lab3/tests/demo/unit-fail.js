import assert from 'node:assert/strict'
import test from 'node:test'
import { calculateOrder } from '../../server/domain.js'

test('демонстрация quality gate: заведомо неверная ожидаемая цена', () => {
  const order = calculateOrder([{ productId: 2, quantity: 1 }])
  assert.equal(order.total, 1)
})
