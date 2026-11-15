import { describe, expect, it } from 'vitest';
import { inr, inrExact } from './format';

describe('inrExact', () => {
  it('uses Indian digit grouping', () => {
    expect(inrExact(4829770)).toBe('₹48,29,770');
    expect(inrExact(1_00_00_000)).toBe('₹1,00,00,000');
  });
  it('shows paise only when there are any, always two digits', () => {
    expect(inrExact(1234.5)).toBe('₹1,234.50');
    expect(inrExact(1234)).toBe('₹1,234');
  });
  it('handles zero, negative zero and negatives', () => {
    expect(inrExact(0)).toBe('₹0');
    expect(inrExact(-0)).toBe('₹0');
    expect(inrExact(-0.004)).toBe('₹0');
    expect(inrExact(-530000)).toBe('-₹5,30,000');
  });
  it('says not available for non-finite input', () => {
    expect(inrExact(NaN)).toBe('not available');
    expect(inrExact(Infinity)).toBe('not available');
  });
});

describe('inr', () => {
  it('shows whole rupees under one lakh', () => {
    expect(inr(0)).toBe('₹0');
    expect(inr(99999)).toBe('₹99,999');
  });
  it('switches to lakh at 1,00,000, including when rounding reaches it', () => {
    expect(inr(99999.6)).toBe('₹1 L');
    expect(inr(100000)).toBe('₹1 L');
  });
  it('rounds lakh to one decimal', () => {
    expect(inr(539000)).toBe('₹5.4 L');
    expect(inr(4829770)).toBe('₹48.3 L');
    expect(inr(289999.99999999994)).toBe('₹2.9 L');
  });
  it('promotes 100 L to crore', () => {
    expect(inr(9999999)).toBe('₹1 cr');
    expect(inr(10000000)).toBe('₹1 cr');
  });
  it('rounds crore to one decimal', () => {
    expect(inr(24000000)).toBe('₹2.4 cr');
    expect(inr(99950000)).toBe('₹10 cr');
  });
  it('mirrors negatives and rejects non-finite input', () => {
    expect(inr(-539000)).toBe('-₹5.4 L');
    expect(inr(NaN)).toBe('not available');
    expect(inr(-Infinity)).toBe('not available');
  });
});
