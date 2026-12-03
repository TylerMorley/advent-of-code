import unittest
import day03

class PartOne(unittest.TestCase):
    def test_getInput(self):
        filename = 'testinput03.txt'
        tree_map = day03.getInput(filename)
        self.assertEqual(len(tree_map), 5)
        self.assertEqual(len(tree_map[0]), 5)

    def test_getRowAndColumn(self):
        tree_map = ['#...#', '.....', '.....', '.....', '#...#']
        location = [0,0]
        row,col = day03.getRowAndColumn(tree_map, location)
        self.assertEqual(row, '...#')
        self.assertEqual(col, '...#')

        tree_map = ['.#..#', '.....', '.....', '.#..#', '.....']
        location = [1,0]
        row,col = day03.getRowAndColumn(tree_map, location)
        self.assertEqual(row, '..#')
        self.assertEqual(col, '..#.')

    def test_getIntersection(self):
        row = '...#'
        col = '...#'
        common_trees = day03.getIntersection(row, col)
        self.assertEqual(common_trees, [4])

        row = '.#.#'
        col = '.##.'
        common_trees = day03.getIntersection(row, col)
        self.assertEqual(common_trees, [2])

    def test_isSquare(self):
        tree_map = ['#...#', '.....', '.....', '.....', '#...#']
        location = [0,0]
        distance = 4
        is_square = day03.isSquare(tree_map, location, distance)
        self.assertTrue(is_square)

        tree_map = ['.#..#', '.....', '.....', '.#..#', '.....']
        location = [1,0]
        distance = 3
        is_square = day03.isSquare(tree_map, location, distance)
        self.assertTrue(is_square)

    def test_countSquares(self):
        tree_map = ['#...#', '.....', '.....', '.....', '#...#']
        location = [0,0]
        num_squares = day03.countSquares(tree_map, location)
        self.assertEqual(num_squares, 1)

        location = [1,1]
        num_squares = day03.countSquares(tree_map, location)
        self.assertEqual(num_squares, 0)

    def test_countAllSquares(self):
        tree_map = ['#...#', '.....', '.....', '.....', '#...#']
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 1)
        
        tree_map = ['....#', '.....', '.....', '.....', '#...#']
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 0)
        
        tree_map = ['#####', '#####', '#####', '#####', '#####']
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 30)

        tree_map = ['#...#', '.....', '.....', '.....', '#....']
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 0)
        
        tree_map = ['#.###', '.##.#', '##.##', '.#.#.', '.##.#']
        num_squares = day03.countAllSquares(tree_map)
        self.assertEqual(num_squares, 1)
        
