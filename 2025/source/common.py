from pathlib import Path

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
data_dir = Path(__file__).parent.parent / "data" 