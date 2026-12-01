import unittest
import day01

class PartOne(unittest.TestCase):
    def test_getInputs(self):
        filename = 'testinput01.txt'
        ids = day01.getInputs(filename)
        self.assertEqual(len(ids), 21)

        self.assertEqual(ids[2], 55)

    def test_countIds(self):
        ids = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
        counted = day01.countIds(ids)
        self.assertEqual(len(counted), 6)

    def test_getTopThree(self):
        counted_ids = [[57, 6], [43, 5], [76, 4], [78, 3], [45, 2], [55, 1]]
        top_three = day01.getTopThree(counted_ids)
       
        expected = 186276
        self.assertEqual(top_three, expected)

class PartTwo(unittest.TestCase):
    def test_getBottomThree(self):
        counted_ids = [[57, 6], [43, 5], [76, 4], [78, 3], [45, 2], [55, 1]]
        bottom_three = day01.getBottomThree(counted_ids)

        expected = 193050
        self.assertEqual(expected, bottom_three)
