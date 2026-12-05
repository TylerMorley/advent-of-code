import unittest
import day05

class PartOne(unittest.TestCase):
    def test_getInput(self):
        filename = 'testinput05.txt'
        buttons = day05.getInput(filename)
        expected = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']
        self.assertEqual(buttons, expected)

    def test_buttonAppend(self):
        value = 3
        display = 0
        display = day05.buttonAppend(value, display)
        self.assertEqual(display, 3)
        
        value = 3
        display = 3
        display = day05.buttonAppend(value, display)
        self.assertEqual(display, 33)

    def test_buttonMultiply(self):
        value = 11
        display = 0
        display = day05.buttonMultiply(value, display)
        self.assertEqual(display, 0)

        value = 11
        display = 123
        display = day05.buttonMultiply(value, display)
        self.assertEqual(display, 1353)

    def test_buttonDivide(self):
        value = 7
        display = 118
        display = day05.buttonDivide(value, display)
        self.assertEqual(display, 16)

    def test_buttonReplace(self):
        values = [1, 8]
        display = 101
        display = day05.buttonReplace(values, display)
        self.assertEqual(display, 808)

    def test_buttonOctal(self):
        display = 123
        display = day05.buttonOctal(display)
        self.assertEqual(display, 173)

    def test_buttonBackspace(self):
        display = 26
        display = day05.buttonBackspace(display)
        self.assertEqual(display, 2)

        display = 2
        display = day05.buttonBackspace(display)
        self.assertEqual(display, 0)

    def test_tryButton(self):
        button = '[9]'
        display = 0
        output = day05.tryButton(button, display)
        self.assertEqual(output, 9)

        button = '[*9]'
        display = 9
        output = day05.tryButton(button, display)
        self.assertEqual(output, 81)

        button = '[/2]'
        display = 9
        output = day05.tryButton(button, display)
        self.assertEqual(output, 4)

        button = '[1->9]'
        display = 81
        output = day05.tryButton(button, display)
        self.assertEqual(output, 89)

        button = '[oct]'
        display = 9
        output = day05.tryButton(button, display)
        self.assertEqual(output, 11)

        button = '[bksp]'
        display = 11
        output = day05.tryButton(button, display)
        self.assertEqual(output, 1)

    def test_tryButtons(self):
        buttons = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']
        displays = [0]
        new_display = day05.tryButtons(buttons, displays)
        expected = [9, 0, 0, 0, 0, 0]
        self.assertEqual(sorted(new_display), sorted(expected))
        
        displays = [9]
        new_display = day05.tryButtons(buttons, displays)
        expected = [99, 81, 4, 9, 11, 0]
        self.assertEqual(sorted(new_display), sorted(expected))
        
        displays = [4, 11, 81, 99]
        new_display = day05.tryButtons(buttons, displays)
        self.assertEqual(len(new_display), 24)
        
    def test_getReachableNumbers(self):
        buttons = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']
        reachable_sum = day05.getReachableNumbers(buttons)
        self.assertEqual(reachable_sum, 4268)

class PartTwo(unittest.TestCase):
    def test_getAllReachableNumbers(self):
        buttons = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']
        reachable_sum = day05.getAllReachableNumbers(buttons)
        self.assertEqual(reachable_sum, 35332647)
