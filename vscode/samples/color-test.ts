// @ts-nocheck
// Color test file for the Dark Orion theme.
// Type checking is disabled on purpose: this file only exists to preview token colors.
// TODO: compare every token type below against the palette.

import { readFile } from "node:fs/promises";
import type { Readable } from "node:stream";

/** Order status values. */
export enum OrderStatus {
  Pending = "pending",
  Shipped = "shipped",
  Cancelled = "cancelled",
}

export interface Order {
  id: number;
  customerName: string;
  total: number;
  status: OrderStatus;
  tags?: string[];
}

const MAX_RETRIES = 3;
const TAX_RATE = 0.16;
const EMAIL_PATTERN = /^[\w.+-]+@[\w-]+\.[\w.]+$/i;

function Logged(target: unknown, key: string): void {
  console.log(`Decorated: ${key}`, target);
}

/**
 * Calculates totals for a list of orders.
 * @deprecated Use OrderCalculatorV2 instead.
 */
export class OrderCalculator<T extends Order = Order> {
  private readonly orders: T[] = [];
  protected cache = new Map<number, number>();

  constructor(private readonly currency: string = "USD") {}

  @Logged
  public add(order: T): this {
    if (order.total < 0 || order.status === OrderStatus.Cancelled) {
      throw new Error(`Invalid order #${order.id}: "${order.customerName}"`);
    }
    this.orders.push(order);
    return this;
  }

  public async totalWithTax(): Promise<number> {
    let sum = 0;
    for (const order of this.orders) {
      sum += order.total * (1 + TAX_RATE);
    }
    return Math.round(sum * 100) / 100;
  }

  public isValidEmail(value: string): boolean {
    return EMAIL_PATTERN.test(value) && value.length <= 254;
  }

  public async load(path: string): Promise<Order[] | null> {
    for (let attempt = 1; attempt <= MAX_RETRIES; attempt++) {
      try {
        const raw = await readFile(path, "utf-8");
        return JSON.parse(raw) as Order[];
      } catch (error: unknown) {
        console.warn("Retry", attempt, error);
      }
    }
    return null;
  }
}

const config = {
  name: "dark-orion",
  enabled: true,
  retries: 3,
  ratio: 0.75,
  nothing: null,
  missing: undefined,
  nested: { path: "C:\\temp\\orders\\n.json", hex: "#fbbf24" },
};

const double = (n: number): number => n * 2;
const stream: Readable | undefined = undefined;

export default new OrderCalculator("MXN");
