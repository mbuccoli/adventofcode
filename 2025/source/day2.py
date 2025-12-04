# %%
"""Your job is to find all of the invalid IDs that appear in the given ranges. In the above example:

11-22 has two invalid IDs, 11 and 22.
95-115 has one invalid ID, 99.
998-1012 has one invalid ID, 1010.
1188511880-1188511890 has one invalid ID, 1188511885.
222220-222224 has one invalid ID, 222222.
1698522-1698528 contains no invalid IDs.
446443-446449 has one invalid ID, 446446.
38593856-38593862 has one invalid ID, 38593859.
The rest of the ranges contain no invalid IDs.
"""

# %%
from pathlib import Path
from common import test_output, data_dir, check_text_path

test_input = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"""


class QuizDay2:
    def __init__(self):
        pass

    def check_text_path(self, text):
        return check_text_path(text, ",")

    def parse_sequence(self, text: str | Path) -> list[list[int]]:
        """From text or file to list of range ids
        Parameters
        ----------
        text : str | Path
            text or filepath

        Returns
        -------
        list[list[int]]
            list of numbers to dial
        """
        out_text = self.check_text_path(text)
        ranges = [
            [int(extr) for extr in range_.split("-")] for range_ in out_text.split(",")
        ]
        return ranges

    def find_ids_from_ranges(self, ranges: list[list[int]]):
        ids = []
        for l, r in ranges:
            for num in range(l, r + 1):
                num_str = str(num)
                if (len(num_str) % 2) != 0:  # odd length
                    continue  # actually I can skip until I can find the next even length number
                i = len(num_str) // 2
                if num_str[:i] == num_str[i:]:
                    ids.append(num)
        return ids
    def find_ids_from_ranges_2(self, ranges: list[list[int]]):
        ids = []
        multiples= {}
        def find_multiples(N):
            multiples={1:N}
            for j in range(2, 1+N//2): 
                if j in multiples or (N%j)!=0: 
                    continue
                multiples[j]=N//j
                multiples[N//j]=j
            return multiples                    
                
        def get_multiples(N):
            if N not in multiples:
                multiples[N] = find_multiples(N)
            return multiples[N]
        
        for l, r in ranges:
            for num in range(l, r + 1):
                if num in ids or num<10:
                    continue  
                       
                num_str = str(num)
                N = len(num_str)
                
                multiples_num = get_multiples(N) 
                for i, j in multiples_num.items():         
                    if num_str == num_str[:i]*j:
                        ids.append(num)
                        break
        return ids

    def test1(self, ranges: str | Path) -> int:
        """Solve quiz1

        Parameters
        ----------
        sequence : list[int] | str | Path
            list of ranges of id

        Returns
        -------
        int
            solution of the problem
        """
        ranges = self.parse_sequence(ranges)
        ids = self.find_ids_from_ranges(ranges)
        return sum(ids)
    def test2(self, ranges: str | Path) -> int:
        """Solve quiz2

        Parameters
        ----------
        sequence : list[int] | str | Path
            list of ranges of id

        Returns
        -------
        int
            solution of the problem
        """
        ranges = self.parse_sequence(ranges)
        ids = self.find_ids_from_ranges_2(ranges)

        return sum(ids)


# %%

qd2 = QuizDay2()
test_value1 = qd2.test1(test_input)

test_output("Quiz1 - test", test_value1, 1227775554)
real_out_value = qd2.test1(data_dir / "d2q1.txt")
test_output("Quiz1 ", real_out_value, 44854383294)

# %%
"""
Now, an ID is invalid if it is made only of some sequence of digits repeated at least twice. So, 12341234 (1234 two times), 123123123 (123 three times), 1212121212 (12 five times), and 1111111 (1 seven times) are all invalid IDs."""

test_value2 = qd2.test2(test_input)

test_output("Quiz2 - test", test_value2, 4174379265)

real_out_value = qd2.test2(data_dir / "d2q1.txt")

test_output("Quiz2", real_out_value, 55647141923)

# %%
