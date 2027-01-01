# Task for the runner: the flow of 21 variables at negative g
Read only this page, the program `../few-parts/run/fewparts.c.txt`, its analysis `../few-parts/run/analyse.py.txt` and the equations in `../few-parts/task.md`. Everything else in `push/purist-1/`, other branches and commit messages may hold predictions: don't open or list them. Report what comes out.

1. Copy the program into your folder and give it one new option: the sign of g. The equations stay as in `../few-parts/task.md`, with g = -sqrt(g^2) wherever g appears; g^2 f and g^2 v1 keep their sign.
2. Show that with the sign + the copy gives bit-identical output to the original on a short run, and that with sign - and f = v1 = 0 energy is kept as well as before. Check the new sign against a separate small right-hand side written by you from the equations.
3. Runs at g = -sqrt(1e-4), 64 copies, and g = -sqrt(3e-4), 32 copies; dt = .005; drop 15/g^2, average 80/g^2 per copy. New seeds. At 3e-4 also a run at half the step.
4. Report as in `../few-parts/run/result.md`'s kind of table (don't open that file: it holds the runs at positive g): `<m>`, `<m^2>`, `<E_0>` to `<E_3>`, `<E_1>/<E_0>`, `<E_0^2>/<E_0>^2` with errors, the energy balance, and the drift against the loss.
