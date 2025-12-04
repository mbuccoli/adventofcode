from pathlib import Path

def test_output(prestring: str, out, expected_out):    
    assert out == expected_out, f"❌ {prestring} does not work 😭. {out=}, {expected_out=}"
    print(f"🌲 {prestring} works! 🎅")


data_dir = Path(__file__).parent.parent / "data" 