import unittest
from tp1_1 import main as schedule_requests


class TestRequestScheduling(unittest.TestCase):
    def test_assignment_example(self):
        scheduled_slots, total_profit = schedule_requests([(1, 10), (5, 20)])
        self.assertEqual(scheduled_slots, [0, None, None, None, 1])
        self.assertEqual(total_profit, 30)

    def test_basic_case(self):
        scheduled_slots, total_profit = schedule_requests([(1, 10), (2, 10)])
        self.assertEqual(scheduled_slots, [0, 1])
        self.assertEqual(total_profit, 20)

    def test_empty_input(self):
        scheduled_slots, total_profit = schedule_requests([])
        self.assertEqual(scheduled_slots, [])
        self.assertEqual(total_profit, 0)

    def test_same_deadline_selects_higher_profit(self):
        scheduled_slots, total_profit = schedule_requests([(1, 10), (1, 50), (1, 20)])
        self.assertEqual(scheduled_slots, [1])
        self.assertEqual(total_profit, 50)

    def test_output_order_follows_time_slots(self):
        scheduled_slots, total_profit = schedule_requests([(2, 100), (1, 60)])
        self.assertEqual(scheduled_slots, [1, 0])
        self.assertEqual(total_profit, 160)

    def test_large_deadline_keeps_schedule_size_to_max_deadline(self):
        scheduled_slots, total_profit = schedule_requests([(10, 10), (10, 20)])
        self.assertEqual(scheduled_slots, [None, None, None, None, None, None, None, None, 0, 1])
        self.assertEqual(total_profit, 30)

    def test_non_positive_profit_or_deadline_are_handled_by_current_logic(self):
        scheduled_slots, total_profit = schedule_requests([(0, 10), (2, 0), (3, -1), (2, 7)])
        self.assertEqual(scheduled_slots, [1, 3, 2])
        self.assertEqual(total_profit, 6)

    def test_equal_profit_prioritizes_input_order(self):
        scheduled_slots, total_profit = schedule_requests([(2, 50), (1, 50)])
        self.assertEqual(scheduled_slots, [1, 0])
        self.assertEqual(total_profit, 100)


if __name__ == "__main__":
    unittest.main()
