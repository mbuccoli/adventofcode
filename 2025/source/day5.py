# %%
"""
The database operates on ingredient IDs. It consists of a list of fresh ingredient ID ranges, a blank line, and a list of available ingredient IDs. For example:

"""

# %%
from pathlib import Path

from common import test_output, data_dir, check_text_path


test_input = """3-5
10-14
16-20
12-18

1
5
8
11
17
32"""


class QuizDay5:
    def __init__(self):
        self.ingredient = []
        self.ranges = []

    def parse(self, text: str):
        self.ingredients = [int(elem) for elem in text.split("\n\n")[1].split("\n")]
        self.ranges = [
            [int(elem) for elem in line.split("-")]
            for line in text.split("\n\n")[0].split("\n")
        ]

    def get_fresh_ingredients(self):
        fresh_ingredients = []
        for ingredient in self.ingredients:
            for range_ in self.ranges:
                if ingredient >= range_[0] and ingredient <= range_[1]:
                    fresh_ingredients.append(ingredient)
                    break
        return len(fresh_ingredients)

    def overlap_ranges(self, range_i, range_j):
        return (
            range_j[0] <= range_i[0] <= range_j[1]
            or range_j[0] <= range_i[1] <= range_j[1]
            or range_i[0] <= range_j[0] <= range_i[1]
            or range_i[0] <= range_j[1] <= range_i[1]
        )

    def collapse_ranges(self):
        num_collapsed = 0
        new_ranges = []
        collapsed_j = []

        for i, range_i in enumerate(self.ranges[:-1]):
            if i in collapsed_j:
                continue
            for j, range_j in enumerate(self.ranges[i + 1 :]):
                j += i + 1
                if self.overlap_ranges(range_i, range_j):
                    range_i[0] = min(range_i[0], range_j[0])
                    range_i[1] = max(range_i[1], range_j[1])
                    num_collapsed += 1
                    collapsed_j.append(j)
            new_ranges.append(range_i)
        if len(self.ranges) - 1 not in collapsed_j:
            new_ranges.append(self.ranges[-1])
        self.ranges = new_ranges

        if num_collapsed > 0:
            return self.collapse_ranges()


    def count_all_fresh_ingredients(self):
        num_good_ids = 0
        for range_ in self.ranges:
            num_good_ids += range_[1] - range_[0] + 1
        return num_good_ids

    def test1(self, text: str | Path) -> int:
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
        return self.get_fresh_ingredients()

    def test2(self, text: str | Path) -> int:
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
        self.collapse_ranges()
        return self.count_all_fresh_ingredients()


# %%

qd5 = QuizDay5()
test_value1 = qd5.test1(test_input)

test_output("Quiz5 - test", test_value1, 3)

real_out_value = qd5.test1(data_dir / "d5.txt")
test_output("Quiz1 ", real_out_value, 821)

# %%
"""
Once a roll of paper can be accessed by a forklift, it can be removed. Once a roll of paper is removed, the forklifts might be able to access more rolls of paper, which they might also be able to remove. 
"""

test_value2 = qd5.test2(test_input)

test_output("Quiz2 - test", test_value2, 14)

real_out_value = qd5.test2(data_dir / "d5.txt")
test_output("Quiz2", real_out_value, 344771884978261)
# %%