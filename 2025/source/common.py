from pathlib import Path
from typing import Callable
def test_output(prestring: str, out, expected_out):    
    assert out == expected_out, f"❌ {prestring} does not work 😭. {out=}, {expected_out=}"
    print(f"🌲 {prestring} works! 🎅")

def check_text_path(text: str|Path, must_contain:str="\n")-> str:
    """Check if the text is actually a text to be parsed or a filename to be read

    Parameters
    ----------
    text : str | Path
        text or path
    must_contain : str, optional
        something the text should contain, by default "\n"

    Returns
    -------
    str
        text ot be parsed
    """
    if isinstance(text, Path) or (isinstance(text, str) and not must_contain in text):
        with open(text, "r") as fp:
            out_text = fp.read()        
    else:
        out_text = text
    return out_text

def parse_map_to_int(text:str, str_to_int: dict | Callable={}):
    
    mat=[]
    if isinstance(str_to_int,dict):
        for line in text.split("\n"):        
            row=[str_to_int[elem] for elem in line]
            mat.append(row)
    else:
        for line in text.split("\n"):            
            row=[str_to_int(elem) for elem in line]
            mat.append(row)
    return mat

        

data_dir = Path(__file__).parent.parent / "data" 