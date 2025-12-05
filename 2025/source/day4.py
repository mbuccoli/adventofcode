# %%
"""
The forklifts can only access a roll of paper if there are fewer than four rolls of paper in the eight adjacent positions. 
If you can figure out which rolls of paper the forklifts can access, they'll spend less time looking and more time breaking
 down the wall to the cafeteria.

"""

# %%
from pathlib import Path

from common import test_output, data_dir, check_text_path, parse_map_to_int

import numpy as np

test_input = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""



class QuizDay4:
    def __init__(self):
        pass
    def count_map(self, np_map:np.ndarray)->np.ndarray:
        N, M = np_map.shape
        new_map = np.zeros((N+2,M+2))
        new_map[:N,:M]+=np_map 
        new_map[1:N+1,:M]+=np_map
        new_map[2:N+2,:M]+=np_map

        new_map[:N,1:M+1]+=np_map
        #new_map[1:N+1,1:M+1]+=np_map
        new_map[2:N+2,1:M+1]+=np_map

        new_map[:N,2:M+2]+=np_map
        new_map[1:N+1,2:M+2]+=np_map
        new_map[2:N+2,2:M+2]+=np_map

        return new_map[1:-1, 1:-1]*np_map 
    def test1(self, text: str | Path) -> int:
        """Solve quiz1

        Parameters
        ----------
        text :  str | Path
            map of roller

        Returns
        -------
        int
            solution of the problem
        """
        text_map = check_text_path(text)        
        self.np_map = np.array(parse_map_to_int(text_map, {".":0, "@":1}))
        self.c_map = self.count_map(self.np_map)
        return np.sum(((self.c_map<4) & (self.np_map==1)).astype(int))
    def test2(self, text: str | Path) -> int:
        """Solve quiz2

        Parameters
        ----------
        text :  str | Path
            map of roller


        Returns
        -------
        int
            solution of the problem
        """
        text_map = check_text_path(text)        
        
        self.np_map = np.array(parse_map_to_int(text_map, {".":0, "@":1}))
        tot_num = 0
        while True:
            self.c_map = self.count_map(self.np_map)
            idxs = (self.c_map<4) & (self.np_map==1)
            num_i = np.sum(idxs.astype(int))
            if num_i==0:
                break
            tot_num+=num_i
            self.np_map[idxs] = 0
        return tot_num


# %%

qd4 = QuizDay4()
test_value1 = qd4.test1(test_input)

test_output("Quiz4 - test", test_value1, 13)

real_out_value = qd4.test1(data_dir / "d4q1.txt")
test_output("Quiz1 ", real_out_value, 1320)

# %%
"""
Once a roll of paper can be accessed by a forklift, it can be removed. Once a roll of paper is removed, the forklifts might be able to access more rolls of paper, which they might also be able to remove. 
"""

test_value2 = qd4.test2(test_input)

test_output("Quiz2 - test", test_value2, 43)

real_out_value = qd4.test2(data_dir / "d4q1.txt")

test_output("Quiz2", real_out_value, 8354)

# %%
