import unittest
import day02

class PartOne(unittest.TestCase):
    def test_getInput(self):
        filename = 'testinput02.txt'
        program = day02.getInput(filename)
        expected = 'obbvb'
        self.assertEqual(program, expected)

    def test_getDistance(self):
        initial_pos = 'r'
        pos_2 = 'o'
        distance = day02.getDistance(initial_pos, pos_2)
        self.assertEqual(distance, 1)

        pos_2 = 'o'
        pos_3 = 'b'
        distance = day02.getDistance(pos_2, pos_3)
        self.assertEqual(distance, 3)

        pos_3 = 'b'
        pos_4 = 'b'
        distance = day02.getDistance(pos_3, pos_4)
        self.assertEqual(distance, 6)

    def test_calcDistance(self):
        program = 'obbvb'
        distance = day02.calcDistance(program)
        self.assertEqual(distance, 16)

        program_2 = 'roygbv'
        distance = day02.calcDistance(program_2)
        self.assertEqual(distance, 11)

        program_3 = 'vbgyor'
        distance = day02.calcDistance(program_3)
        self.assertEqual(distance, 30)

        program_4 = 'vvvvvv'
        distance = day02.calcDistance(program_4)
        self.assertEqual(distance, 35)

class PartTwo(unittest.TestCase):
    def test_maxDistance(self):
        current_pos = 'r'
        program = 'rybryb'
        color, distance = day02.maxDistance(current_pos, program)
        self.assertEqual(color, 'r')
        self.assertEqual(distance, 6)
        
    def test_calcDistance_2(self):
        long_mode = True
        program = 'rybryb'
        distance = day02.calcDistance(program, long_mode)
        self.assertEqual(distance, 32)

        program = 'vrvbvg'
        distance = day02.calcDistance(program, long_mode)
        self.assertEqual(distance, 33)

        program = 'groovyyoyo'
        distance = day02.calcDistance(program, long_mode)
        self.assertEqual(distance, 55)
        
        program = 'roygbvroygbvroygbv'
        distance = day02.calcDistance(program, long_mode)
        self.assertEqual(distance, 103)
