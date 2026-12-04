import unittest
import day04

class PartOne(unittest.TestCase):
    def test_getInput(self):
        filename = 'testinput04.txt'
        barcodes = day04.getInput(filename)
        self.assertEqual(len(barcodes), 6)

    def test_isAcceptableSequence(self):
        barcode = 'rgbrgbrgbr'
        sequence = 'rgb'
        is_acceptable = day04.isAcceptableSequence(sequence, barcode)
        self.assertTrue(is_acceptable)
        sequence = 'rgbr'
        is_acceptable = day04.isAcceptableSequence(sequence, barcode)
        self.assertFalse(is_acceptable)

        barcode = '?rv'
        sequence = 'orv'
        is_acceptable = day04.isAcceptableSequence(sequence, barcode)
        self.assertTrue(is_acceptable)
        sequence = 'vr'
        is_acceptable = day04.isAcceptableSequence(sequence, barcode)
        self.assertTrue(is_acceptable)
    
    def test_findNextColor(self):
        barcode = '?rv'
        index = 0
        jump = 2
        next_color = day04.findNextColor(index, jump, barcode)
        self.assertEqual(next_color, 'v')

        barcode = '???'
        index = 0
        jump = 2
        next_color = day04.findNextColor(index, jump, barcode)
        self.assertEqual(next_color, None)

    def test_findSequenceAtLength(self):
        barcode = '?rv'
        length = 1
        sequence = day04.findSequenceAtLength(barcode, length)
        self.assertEqual(sequence, None)

        barcode = '?rv'
        length = 2
        sequence = day04.findSequenceAtLength(barcode, length)
        self.assertEqual(sequence, 'vr')

        barcode = 'g?o'
        length = 3
        sequence = day04.findSequenceAtLength(barcode, length)
        self.assertEqual(len(sequence), 3)
        self.assertEqual(sequence[0], 'g')
        self.assertEqual(sequence[2], 'o')

    def test_findShortestSequence(self):
        barcode = 'rgbrgbrgbr'
        sequence = day04.findShortestSequence(barcode)
        self.assertEqual(sequence, 'rgb')

        barcode = '??b?????'
        sequence = day04.findShortestSequence(barcode)
        self.assertEqual(sequence, 'b')

        barcode = '???'
        sequence = day04.findShortestSequence(barcode)
        self.assertEqual(len(sequence), 1)
        self.assertTrue(sequence in 'roygbv')

        barcode = '?rv'
        sequence = day04.findShortestSequence(barcode)
        self.assertEqual(sequence, 'vr')

        barcode = 'o??v???y'
        sequence = day04.findShortestSequence(barcode)
        self.assertEqual(len(sequence), 5)
        self.assertEqual(sequence[0], 'o')
        self.assertEqual(sequence[2], 'y')
        self.assertEqual(sequence[3], 'v')

        barcode = 'g?o'
        sequence = day04.findShortestSequence(barcode)
        self.assertEqual(len(sequence), 3)
        self.assertEqual(sequence[0], 'g')
        self.assertEqual(sequence[2], 'o')

        barcode = '??bg?v??'
        sequence = day04.findShortestSequence(barcode)
        self.assertEqual(len(sequence), 4)
        self.assertEqual(sequence[1], 'v')
        self.assertEqual(sequence[2], 'b')
        self.assertEqual(sequence[3], 'g')

    def test_getRequiredInstructions(self):
        barcodes = ['rgbrgbrgbr', '?rv', 'o??v???y', '??bg?v??', '??b?????', '???']
        instructions = day04.getRequiredInstructions(barcodes)
        self.assertEqual(instructions, 16)

class PartTwo(unittest.TestCase):
    def test_createLongBarcode(self):
        barcodes = ['rro??', '?g', '?g???', '??r?????', '??g?', '??', 'yy?v?o', '???v', 'b?g??', '?y??v?or', '????r?o', '??', '?????', '?r??v?r']
        long_barcode = day04.createLongBarcode(barcodes)
        self.assertEqual(long_barcode, 'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r')
        
    def test_findShortestSequence(self):
        barcode = 'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'
        sequence = day04.findShortestSequence(barcode)
        self.assertEqual(len(sequence), 16)
