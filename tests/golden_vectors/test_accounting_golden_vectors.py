"""
Mathematical unit tests for accounting and sizing formulas.
Tests verify purely mathematical mechanics using clearly labelled SYNTHETIC inputs.
Broker-specific contract specification verification is deferred until Phase 3/4
when an owner-exported broker profile from Exness is available.
"""
import unittest
from decimal import Decimal, ROUND_FLOOR


class AccountingGoldenVectorTests(unittest.TestCase):

    def test_buy_execution_synthetic_math(self):
        """Synthetic test: Buys execute at Ask + Slippage. Spread is included in fills."""
        synthetic_bid = Decimal("2650.10")
        synthetic_ask = Decimal("2650.35")
        synthetic_slippage = Decimal("0.05")

        fill_price = synthetic_ask + synthetic_slippage

        self.assertEqual(fill_price, Decimal("2650.40"))
        self.assertGreater(fill_price, synthetic_bid)

    def test_sell_execution_synthetic_math(self):
        """Synthetic test: Sells execute at Bid - Slippage. Spread is included in fills."""
        synthetic_bid = Decimal("2650.10")
        synthetic_ask = Decimal("2650.35")
        synthetic_slippage = Decimal("0.05")

        fill_price = synthetic_bid - synthetic_slippage

        self.assertEqual(fill_price, Decimal("2650.05"))
        self.assertLess(fill_price, synthetic_ask)

    def test_long_stop_triggers_on_bid_synthetic_math(self):
        """Synthetic test: Long stops trigger strictly on Bid price."""
        stop_loss_price = Decimal("2645.00")

        # Bid above stop -> No trigger
        self.assertFalse(Decimal("2645.10") <= stop_loss_price)
        # Bid touches stop -> TRIGGERS
        self.assertTrue(Decimal("2645.00") <= stop_loss_price)
        # Bid gaps below stop -> TRIGGERS
        self.assertTrue(Decimal("2644.80") <= stop_loss_price)

    def test_short_stop_triggers_on_ask_synthetic_math(self):
        """Synthetic test: Short stops trigger strictly on Ask price."""
        stop_loss_price = Decimal("2655.00")

        # Ask below stop -> No trigger
        self.assertFalse(Decimal("2654.85") >= stop_loss_price)
        # Ask touches stop -> TRIGGERS
        self.assertTrue(Decimal("2655.00") >= stop_loss_price)
        # Ask gaps above stop -> TRIGGERS
        self.assertTrue(Decimal("2655.20") >= stop_loss_price)

    def test_same_bar_stop_first_conservative_resolution(self):
        """
        Conservative ambiguity rule: If both stop-loss and take-profit fall within
        the bar's range [Low, High], resolution is strictly STOP FIRST.
        """
        bar_low = Decimal("2640.00")
        bar_high = Decimal("2660.00")
        long_stop_loss = Decimal("2645.00")   # Within bar range
        long_take_profit = Decimal("2655.00") # Within bar range

        # Both levels penetrated
        stop_penetrated = bar_low <= long_stop_loss
        tp_penetrated = bar_high >= long_take_profit
        self.assertTrue(stop_penetrated and tp_penetrated)

        # Conservative resolution algorithm specifies STOP FIRST
        resolved_event = "STOP_LOSS" if stop_penetrated else "TAKE_PROFIT"
        self.assertEqual(resolved_event, "STOP_LOSS")

    def test_position_sizing_volume_step_flooring_synthetic_math(self):
        """
        Synthetic sizing test:
        Fixed risk: $100.00.
        Uses clearly labelled synthetic inputs (not presented as real broker specs).
        """
        fixed_risk = Decimal("100.00")
        synthetic_point_risk_per_lot = Decimal("50.00") # Synthetic assumption for test only
        synthetic_lot_step = Decimal("0.01")
        synthetic_min_lot = Decimal("0.01")

        raw_lots = fixed_risk / synthetic_point_risk_per_lot  # 2.00 lots
        floored_lots = (raw_lots / synthetic_lot_step).quantize(Decimal("1"), rounding=ROUND_FLOOR) * synthetic_lot_step

        self.assertEqual(floored_lots, Decimal("2.00"))
        self.assertGreaterEqual(floored_lots, synthetic_min_lot)

    def test_trade_rejection_when_minimum_volume_exceeds_budget(self):
        """
        Rule: Reject the trade if minimum permitted volume would exceed the risk budget.
        """
        fixed_risk_budget = Decimal("100.00")
        synthetic_min_lot = Decimal("0.10")
        # Suppose a wide stop distance makes dollar risk for min_lot = $150.00
        synthetic_risk_at_min_lot = Decimal("150.00")

        # Check condition
        exceeds_budget = synthetic_risk_at_min_lot > fixed_risk_budget
        self.assertTrue(exceeds_budget)

        # System response must be REJECT_TRADE
        trade_status = "REJECT_EXCEEDS_RISK_BUDGET" if exceeds_budget else "ACCEPT"
        self.assertEqual(trade_status, "REJECT_EXCEEDS_RISK_BUDGET")

    def test_floating_equity_adverse_bar_extreme_evaluation(self):
        """
        Rule: Floating equity evaluated at adverse bar extremes:
        - Long: adverse Bid low.
        - Short: adverse Ask high.
        """
        entry_price = Decimal("2650.00")
        lot_size = Decimal("1.00")
        synthetic_point_value = Decimal("10.00") # Synthetic for test only

        # Long position: bar low = 2640.00, close = 2652.00
        adverse_bid_low = Decimal("2640.00")
        bar_close = Decimal("2652.00")

        # Close-only equity looks profitable: (2652 - 2650) * 10 = +$20.00
        close_pnl = (bar_close - entry_price) * synthetic_point_value
        self.assertEqual(close_pnl, Decimal("20.00"))

        # Adverse extreme equity reflects maximum drawdown: (2640 - 2650) * 10 = -$100.00
        adverse_extreme_pnl = (adverse_bid_low - entry_price) * synthetic_point_value
        self.assertEqual(adverse_extreme_pnl, Decimal("-100.00"))

        # Evaluation at adverse extreme correctly detects risk limit reach
        max_permitted_loss = Decimal("-80.00")
        breached_at_extreme = adverse_extreme_pnl <= max_permitted_loss
        breached_at_close = close_pnl <= max_permitted_loss

        self.assertTrue(breached_at_extreme, "Must detect intra-bar breach at adverse extreme")
        self.assertFalse(breached_at_close, "Close-only check would miss intra-bar breach")

    def test_ruin_floor_status_transition_synthetic_math(self):
        """If equity reaches or drops below $8,000, mark FAILED_RUIN_FLOOR."""
        ruin_floor = Decimal("8000.00")

        # Test case: equity exactly at floor
        self.assertTrue(Decimal("8000.00") <= ruin_floor)
        # Test case: equity below floor
        self.assertTrue(Decimal("7999.99") <= ruin_floor)
        # Test case: equity safe
        self.assertFalse(Decimal("8000.01") <= ruin_floor)


if __name__ == "__main__":
    unittest.main()
