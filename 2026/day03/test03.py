import unittest
import day03

class PartOne(unittest.TestCase):
    def test_getInput(self):
        filename = 'testinput03.txt'
        tree_map = day03.getInput(filename)
        self.assertEqual(len(tree_map), 5)
        self.assertEqual(len(tree_map[0]), 5)

    def test_getRow(self):
        tree_map = {'0-0', '4-0','0-4', '4-4'}
        location = '0-0'
        row = day03.getRow(tree_map, location)
        self.assertEqual(row, ['4-0'])

        tree_map = {'1-0', '4-0','1-3', '4-3'}
        location = '1-0'
        row = day03.getRow(tree_map, location)
        self.assertEqual(row, ['4-0'])

    def test_checkOtherCorners(self):
        corners = ['0-0', '4-0']
        tree_map = {'0-4', '4-4'}
        is_square = day03.checkOtherCorners(corners, tree_map)
        self.assertTrue(is_square)

        corners = ['1-0', '4-0']
        tree_map = {'1-3', '4-3'}
        is_square = day03.checkOtherCorners(corners, tree_map)
        self.assertTrue(is_square)

    def test_countSquares(self):
        tree_map = {'0-0','4-0','0-4', '4-4'}
        location = '0-0'
        num_squares = day03.countSquares(tree_map, location)
        self.assertEqual(num_squares, 1)

        location = '1-1'
        num_squares = day03.countSquares(tree_map, location)
        self.assertEqual(num_squares, 0)

    def test_countAllSquares(self):
        tree_map = {'0-0','4-0','0-4', '4-4'}
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 1)
        
        tree_map = {'4-0','0-4', '4-4'}
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 0)
        
        tree_map = {'4-2', '2-1', '2-2', '0-2', '3-1', '4-3', '4-0', '1-4', '1-3', '0-1', '1-2', '1-0', '0-4', '2-4', '3-0', '1-1', '4-4', '4-1', '0-0', '3-3', '0-3', '3-4', '2-0', '3-2', '2-3'}
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 30)

        tree_map = ['#...#', '.....', '.....', '.....', '#....']
        tree_map = day03.getTreeLocations(tree_map)
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 0)
        
        tree_map = ['#.###', '.##.#', '##.##', '.#.#.', '.##.#']
        tree_map = day03.getTreeLocations(tree_map)
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 1)
        
class PartTwo(unittest.TestCase):
    def test_getTreeLocations(self):
        tree_map = ['#...#', '.....', '.....', '.....', '#...#']
        tree_locations = day03.getTreeLocations(tree_map)
        expected = {'0-0', '4-0','0-4', '4-4'}
        self.assertEqual(tree_locations, expected)
        
        tree_map = ['.#..#', '.....', '.....', '.#..#', '.....']
        tree_locations = day03.getTreeLocations(tree_map)
        expected = {'1-0', '4-0','1-3', '4-3'}
        self.assertEqual(tree_locations, expected)
