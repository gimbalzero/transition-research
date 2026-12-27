# Reading box E, once, on the machine that ran it (Bertrand, 27 December; rules in [amendment_E.md](amendment_E.md))

Only after E's log says `end at t = 50`. A has passed M1 and M2, M4 is undecided (not failed) and A is extended, so E may be read. Nothing is looked at in between, nothing is run twice with other settings.

    git fetch origin claude/push-truth-library
    git checkout FETCH_HEAD -- reports/turbmom_ops/push/truth-library/data tools/chdns_reach.py
    D=reports/turbmom_ops/push/truth-library/data; mkdir -p runs/chdns/out
    python tools/chdns_stats.py runs/chdns/E runs/chdns/out/E --t0 10
    python tools/chdns_boxes.py $D/A runs/chdns/out/E --marks $D/marks_t210.txt --run runs/chdns/E > $D/box_E.txt
    cat runs/chdns/E/snap_*.npz | sha256sum; ls runs/chdns/E/snap_* | wc -l      (both into box_E_status.md)
    for x in profiles budget_uu budget_vv budget_ww budget_uv share; do cp runs/chdns/out/E_$x.npz $D/; done

Push `data/box_E.txt` and the six `E_*.npz` whatever the words are; leave out any file over 5 MB (its hash and size then). `tools/chdns_reach.py` isn't run on E: the amendment allows no words on spectra or longer motions.
Two or three threads, about half an hour. If the program says NOT READ or stops, push what it printed and tell me; change nothing.
