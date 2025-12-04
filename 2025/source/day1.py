# %%
"""The safe has a dial with only an arrow on it; around the dial are the numbers 0 through 99 in order. As you turn the dial, it makes a small click noise as it reaches each number.

The attached document (your puzzle input) contains a sequence of rotations, one per line, which tell you how to open the safe. A rotation starts with an L or R which indicates whether the rotation should be to the left (toward lower numbers) or to the right (toward higher numbers). Then, the rotation has a distance value which indicates how many clicks the dial should be rotated in that direction.

So, if the dial were pointing at 11, a rotation of R8 would cause the dial to point at 19. After that, a rotation of L19 would cause it to point at 0.

Because the dial is a circle, turning the dial left from 0 one click makes it point at 99. Similarly, turning the dial right from 99 one click makes it point at 0.

So, if the dial were pointing at 5, a rotation of L10 would cause it to point at 95. After that, a rotation of R5 could cause it to point at 0.

The dial starts by pointing at 50.

You could follow the instructions, but your recent required official North Pole secret entrance security training seminar taught you that the safe is actually a decoy. The actual password is the number of times the dial is left pointing at 0 after any rotation in the sequence.

For example, suppose the attached document contained the following rotations:

Following these rotations would cause the dial to move as follows:

The dial starts by pointing at 50.
The dial is rotated L68 to point at 82.
The dial is rotated L30 to point at 52.
The dial is rotated R48 to point at 0.
The dial is rotated L5 to point at 95.
The dial is rotated R60 to point at 55.
The dial is rotated L55 to point at 0.
The dial is rotated L1 to point at 99.
The dial is rotated L99 to point at 0.
The dial is rotated R14 to point at 14.
The dial is rotated L82 to point at 32.
Because the dial points at 0 a total of three times during this process, the password in this example is 3.
"""

# %%
from pathlib import Path
import os
from common import test_output, data_dir

test_input = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""

class QuizDay1:
    def __init__(self, number_of_dials=100, starting_point=50):
        self.sp = starting_point
        self.nod = number_of_dials

    def parse_sequence(self, text: str | Path)->list[int]:
        """From text or file to list of numbers (L is negative)

        Parameters
        ----------
        text : str | Path
            text or filepath

        Returns
        -------
        list[int]
            list of numbers to dial
        """
        if isinstance(text, Path) or (isinstance(text, str) and not "\n" in text):
            with open(text, "r") as fp:
                out_text = fp.read()
        
        else:
            out_text = text
        seq=[]
        signs= {"L": -1, "R":1}
        for line in out_text.split("\n"):
            seq.append( signs[line[0]]*int(line[1:]))
        return seq

    def get_sequence(self, input_sequence: list[int])-> list[int]:
        """From instructions to sequence of dialed

        Parameters
        ----------
        input_sequence : list[int]
            list of instructions

        Returns
        -------
        list[int]
            list of dialed numbers
        """
        output_sequence=[ ]
        mp = self.sp # mid_point
        for el_in in input_sequence:
            mp = (mp + el_in) % self.nod
            output_sequence.append(mp)
        return  output_sequence

    def test1(self, sequence: list[int] | str | Path, equal_val:int=0)->int:
        """Solve quiz1

        Parameters
        ----------
        sequence : list[int] | str | Path
            list of instructions or string of text or path iwth content
        equal_val : int, optional
            values equal to which need to be counted, by default 0

        Returns
        -------
        int
            solution of the problem
        """
        if isinstance(sequence, (str, Path)):
            sequence = self.get_sequence(self.parse_sequence(sequence))
        num_0=0
        for  out_el in sequence:
            if out_el == equal_val:
                num_0 +=1
        return num_0

    def get_sequence_2(self, input_sequence: list[int])-> list[int, int]:
        """get sequence for quiz 2, including number of round 

        Parameters
        ----------
        input_sequence : list[int]
            list of instructions

        Returns
        -------
        list[int, int]
            list of final gear and number of turns
        """
        output_sequence=[ ]
        mp = self.sp # mid_point
        for el_in in input_sequence:
             
            n0 = (mp + el_in) // self.nod    
            if el_in <0 and (mp+el_in)%self.nod==0:
                n0-=1
            elif el_in < 0 and mp ==0:
                n0+=1

            mp = (mp + el_in) % self.nod
            
            output_sequence.append((mp, abs(n0)))
        return  output_sequence



    def test2(self, sequence:list[tuple[int]] | str | Path, equal_val=0):
        if isinstance(sequence, (str, Path)):
            sequence = self.get_sequence_2(self.parse_sequence(sequence))
        num_0=0
        for el_out, n0_el in sequence:
            num_0 += n0_el

        return num_0
    def dummytest2(self, sequence:list[tuple[int]] | str | Path, equal_val=0):
        if isinstance(sequence, (str, Path)):
            instr_sequence = self.parse_sequence(sequence)
        else:
            instr_sequence = sequence
        mp = self.sp
        n0=0
        for instr in instr_sequence:
            sign = instr / abs(instr)
            mod = abs(instr)
            for _ in range(mod):
                mp = (mp+sign)%self.nod
                n0 += (mp==0)
        return n0


# %%

q1 = QuizDay1(100, 50)


instr_seq=q1.parse_sequence(test_input)
out_seq= q1.get_sequence(instr_seq)
out_value = q1.test1(out_seq)

test_output("Quiz1 - test", out_value, 3)

out_value = q1.test1(test_input)
test_output("Quiz1 - test combined", out_value, 3)

real_out_value = q1.test1(data_dir/"d1q1.txt")
test_output("Quiz1 ", real_out_value, 964)
# %%
"""
You're sure that's the right password, but the door won't open. You knock, but nobody answers. You build a snowman while you think.

As you're rolling the snowballs for your snowman, you find another security document that must have fallen into the snow:

"Due to newer security protocols, please use password method 0x434C49434B until further notice."

You remember from the training seminar that "method 0x434C49434B" means you're actually supposed to count the number of times any click causes the dial to point at 0, regardless of whether it happens during a rotation or at the end of one.

Following the same rotations as in the above example, the dial points at zero a few extra times during its rotations:

The dial starts by pointing at 50.
The dial is rotated L68 to point at 82; during this rotation, it points at 0 once.
The dial is rotated L30 to point at 52.
The dial is rotated R48 to point at 0.
The dial is rotated L5 to point at 95.
The dial is rotated R60 to point at 55; during this rotation, it points at 0 once.
The dial is rotated L55 to point at 0.
The dial is rotated L1 to point at 99.
The dial is rotated L99 to point at 0.
The dial is rotated R14 to point at 14.
The dial is rotated L82 to point at 32; during this rotation, it points at 0 once.
In this example, the dial points at 0 three times at the end of a rotation, plus three more times during a rotation. So, in this example, the new password would be 6.
"""


instr_seq=q1.parse_sequence(test_input)
out_seq_2= q1.get_sequence_2(instr_seq)
out_value = q1.test2(out_seq_2)
dummy_out_value= q1.dummytest2(instr_seq)
#out_value = q1.test2(test_input)
test_output("Quiz2 - test combined", out_value, 6)
test_output("Quiz2 - test dummy", dummy_out_value, 6)
instr_seq=q1.parse_sequence(data_dir/"d1q1.txt")
out_seq_2= q1.get_sequence_2(instr_seq)

real_out_value = q1.test2(data_dir/"d1q1.txt")
real_dummy_value = q1.dummytest2(data_dir/"d1q1.txt")

test_output("Quiz2 dummy", real_dummy_value, 5872)
test_output("Quiz2 ", real_out_value, 5872)
# %%
