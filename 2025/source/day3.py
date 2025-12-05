# %%
"""
The batteries are arranged into banks; each line of digits in your input corresponds to a single bank of batteries. Within each bank, you need to turn on exactly two batteries; the joltage that the bank produces is equal to the number formed by the digits on the batteries you've turned on. For example, if you have a bank like 12345 and you turn on batteries 2 and 4, the bank would produce 24 jolts. (You cannot rearrange batteries.)

You'll need to find the largest possible joltage each bank can produce. In the above example:
"""

# %%
from pathlib import Path

from common import test_output, data_dir, check_text_path, parse_map_to_int


test_input = """987654321111111
811111111111119
234234234234278
818181911112111"""


class QuizDay3:
    def __init__(self):
        self.map = []

    def parse(self, text: str):
        self.map = parse_map_to_int(text, lambda x: int(x))

    def get_max_joltages(self, num=2, line=None):
        if line is None:
            max_joltages = [self.get_max_joltages(num, line) for line in self.map]
            return max_joltages
        tot_num=0
        last_i=0
        for n in range(num, 0, -1):
            tot_num*=10
            max_i = -1
            max_val = -1
            for i, val in enumerate(line[last_i:len(line)-n+1]):
                if val > max_val:
                    max_val = val
                    max_i = i
            last_i += max_i+1
            tot_num += max_val
            

        return tot_num

    def test1(self, text: str | Path, num=2) -> int:
        """Solve quiz1

        Parameters
        ----------
        text :  str | Path
            map of ingrediens IDs and range

        Returns
        -------
        int
            solution of the problem
        """
        text = check_text_path(text)
        self.parse(text)
        max_j = self.get_max_joltages(num=num)
        print(max_j)
        return sum(max_j)
    def test2(self, text: str | Path) -> int:
        """Solve quiz2

        Parameters
        ----------
        text :  str | Path
            map of ingrediens IDs and range

        Returns
        -------
        int
            solution of the problem
        """
        return self.test1(text, 12)


# %%

qd3 = QuizDay3()
test_value1 = qd3.test1(test_input)

test_output("Quiz5 - test", test_value1, 357)


real_out_value = qd3.test1(data_dir / "d3.txt")
test_output("Quiz1 ", real_out_value, 17346)

# %%
"""
Now, you need to make the largest joltage by turning on exactly twelve batteries within each bank.
"""

test_value2 = qd3.test2(test_input)

test_output("Quiz2 - test", test_value2, 3121910778619)

real_out_value = qd3.test2(data_dir / "d3.txt")
test_output("Quiz2", real_out_value, 172981362045136)
# %%
