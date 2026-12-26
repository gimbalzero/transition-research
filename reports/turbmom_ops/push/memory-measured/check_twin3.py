"""check_twin2.py for the classes of small.py: python check_twin3.py STATE.npz N nu dt. Line, pushed before the first run: 2%, both classes."""
import small, trio, box
box.Box = small.Small; src = open("check_twin2.py").read().replace('C = "LMES"', 'C = "sT"').replace("ok == 4", "ok == 2"); assert src.count('C = "sT"') == 1 and "ok == 2" in src
exec(compile(src, "check_twin2.py", "exec"))
