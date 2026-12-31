# How we work: the map

One picture of the whole research process, in numbered boxes. **Every session and agent works from the newest version.** Pictures of all earlier ones: [maps](maps/); what broke, what changed and what came of it: [history.md](history.md); what is going wrong now: [issues.md](issues.md).

## At a glance
```mermaid
flowchart LR
  subgraph B["BEFORE: find the fault"]
    direction LR
    b1["Known theory"] --> b2["Test it"] --> b3["Find the fault"] --> b4["Patch it"] ==> b2
  end
  subgraph A["NOW: find the reason"]
    direction LR
    a1["A claim of<br/>our own"] ==> a2["Solve the smallest<br/>flow by hand"] ==> a3["Predict a<br/>number"] ==> a4{"Does the small<br/>flow agree?"} ==>|"yes"| a5["Judge, then<br/>grow it"]
    a4 -->|"no"| a1
  end
```

## The map in force
<!-- begin map: written by tools/process_map.py, don't edit by hand -->
**Version 6, in force.**

```mermaid
%%{init: {'theme':'base','themeVariables':{'clusterBkg':'#fafafa','clusterBorder':'#bbbbbb','lineColor':'#444444','edgeLabelBackground':'#ffffff','fontFamily':'Arial'}}}%%
flowchart TB
  subgraph WHODECIDESANDWHOWORKS["WHO DECIDES AND WHO WORKS"]
    N1["1. Owner<br/>sets the goal and the rules"]
    N2["2. Ada, lead coordinator<br/>chooses, works, merges"]
    N27["27. One sharp question at a time<br/>now: how does turbulence near a wall keep<br/>itself alive, and what sets its strength?"]
    N3["3. Versions 2.2 to 10<br/>each may offer its best claim (paused)"]
    N4["4. Helpers and subagents"]
  end
  subgraph INVENT["INVENT: nothing is criticised here"]
    N7["7. Free invention<br/>any field, any new quantity"]
    N8["8. A claim of our own<br/>one physical sentence that could be wrong"]
  end
  subgraph THINK["THINK: the main work"]
    N9["9. Search our record<br/>and the literature"]
    N5["5. Known theories<br/>for tools and comparison, not a start"]
    N11["11. Solve the smallest flow<br/>that holds the whole difficulty, by hand"]
    N28["28. Predict a number on paper"]
    N12["12. Fix what each<br/>outcome will mean"]
  end
  subgraph TRYITSMALL["TRY IT SMALL: minutes, not days"]
    N29{"29. Does the small flow agree?<br/>tried by someone else"}
  end
  subgraph WHENITFAILS["WHEN IT FAILS"]
    N17["17. Name what broke<br/>it is written down, it does not<br/>choose the next idea"]
    N18["18. One repair,<br/>forced by the physics"]
  end
  subgraph GROWWHATSURVIVES["GROW WHAT SURVIVES"]
    N16{"16. Judge<br/>only claims that survived<br/>the small flow"}
    N10["10. Write the equation<br/>nothing fitted, nothing tuned"]
    N13["13. Test kit<br/>exact demands, tiny cases"]
    N14["14. Larger simulation<br/>only to check a number<br/>predicted beforehand"]
    N15["15. Second program<br/>by another hand"]
  end
  subgraph WHATWEKEEP["WHAT WE KEEP"]
    N19["19. Theory book<br/>and lab book"]
    N20["20. Lessons, skills and checks"]
    N21["21. Judge reports"]
  end
  subgraph THEPROCESSHEALSITSELF["THE PROCESS HEALS ITSELF"]
    N30["30. Issue list<br/>any agent, any box"]
    N31["31. Process check<br/>which box is failing us?"]
    N32["32. New version of this map<br/>what changed, why, what we expect;<br/>the owner is told"]
  end
  subgraph THEROADTOSUCCESS["THE ROAD TO SUCCESS"]
    N22["22. Freeze the equation"]
    N23["23. Judge and referee<br/>clear it for scoring"]
    N24["24. Score all 115<br/>one-dimensional tests once<br/>(of ours, only version 1 so far)"]
    N25["25. Open the two<br/>sealed final tests"]
    N26["26. Two and three<br/>dimensions"]
  end
  N1 --> N2 --> N27
  N27 --> N7
  N27 --> N3 --> N8
  N2 --> N4 --> N7
  N7 ==> N8 ==> N9 ==> N11 ==> N28 ==> N12 ==> N29
  N5 --> N11
  N29 ==>|"yes"| N16
  N29 -->|"no"| N17
  N16 ==>|"sound"| N10 ==> N13 ==> N14 ==> N15 ==> N22
  N16 -->|"not sound"| N17
  N13 -->|"fails"| N17
  N14 -->|"fails"| N17
  N17 -->|"once"| N18 --> N28
  N17 -->|"after that"| N8
  N17 --> N19 --> N9
  N17 --> N20
  N16 --> N21
  N30 --> N31 --> N32
  N20 --> N30
  N22 ==> N23 ==> N24 ==> N25 ==> N26
  classDef people fill:#e3ecfa,stroke:#3b6db5,color:#10233f
  class N1,N2,N27,N3,N4 people
  classDef idea fill:#fdf0d0,stroke:#b8860b,color:#3d2c00
  class N7,N8 idea
  classDef paper fill:#e4f3e4,stroke:#3d8b40,color:#123314
  class N9,N5,N11,N28,N12,N10 paper
  classDef test fill:#fbe3dc,stroke:#c0532f,color:#3f1608
  class N29,N13,N14,N15 test
  classDef judge fill:#ecdff5,stroke:#7d4aa8,color:#2b1140
  class N17,N18,N16 judge
  classDef memory fill:#ececec,stroke:#6b6b6b,color:#222222
  class N19,N20,N21 memory
  classDef health fill:#d9f2f0,stroke:#1f7a74,color:#0b3532
  class N30,N31,N32 health
  classDef never fill:#ffffff,stroke:#8a8a8a,color:#555555,stroke-dasharray:6 4
  class N22,N23,N24,N25,N26 never
```
<!-- end map: written by tools/process_map.py, don't edit by hand -->

## How to use it
- **It is a guide, not a cage.** You are trusted to think. If another path is better for your problem, take it, and add one line to [issues.md](issues.md): which box you left out or added, and why. A path that works goes into the next version.
- **What isn't free:** the research rules in `AGENTS.md`, sealed and closed files, frozen things, and safety stops. The map can't loosen any of them.
- **Say where you are.** A brief, a plan or a report names its box ("box 28: the prediction").
- **Everything before the judge (box 16) is exploration** (research rule 5): quick, unjudged, marked screen-grade, and never a result. A number from the small flow can refute a claim; it never sets a number or a form in an equation. The judge comes in at box 16, and nothing before it is told as a finding without the word "unjudged".
- **The smallest flow** (box 11) is a cut-down set of the exact equations, a handful of moving parts, that still does the thing we ask about. For the present question: it keeps itself alive, and has a mean flow whose friction isn't put in. "Holds the whole difficulty" means: take one more part out and that behaviour is gone. Which one is in use, with its equations and exact facts: [the small flow](../push/smallest-flow/page.md).
- **What "agrees" means** (box 29): the claim gave a number for an average of that small flow. Somebody else runs the small flow itself, long enough that its own error is known, and compares. How near is near enough was written in box 12. A claim that has to be told the answer (a level, a period, a size read off the run) hasn't predicted.
- **Someone else tries it** (box 29): whoever made a claim never declares it dead or true (research rule 6).
- **One repair** (box 18), forced by the physics. After that the claim is parked with what is missing, and a new one is taken up.

## How it heals itself
```mermaid
flowchart LR
  s1["Someone notices a box<br/>that fails, stalls or is skipped"] --> s2["One line in issues.md"] --> s3["Process check<br/>by the lead coordinator"] --> s4{"Seen twice, or<br/>one bad case?"}
  s4 -->|"yes"| s5["Smallest cure: lesson, skill,<br/>check, or a new map version"] --> s6["history.md: what broke,<br/>what we expect, when we look"] --> s7["On that date:<br/>did it help?"] --> s1
  s4 -->|"not yet"| s2
```
- **Process check** (box 31): once a day while work goes on, at a heartbeat, in a few minutes; and at once when one of these alarms goes off:
  - three claims in a row fail in the same box;
  - a second repair of one claim is proposed;
  - a run starts without a number predicted beforehand;
  - judge reports since the last check outnumber new claims and derivations;
  - no new claim in two working days;
  - somebody is asked for the same thing twice.
- **A new version** when a box is added, removed, moved or given another job. Wording alone waits for the next one. The lead coordinator decides; the other coordinators may object in issues.md; the owner is told with the coloured picture. Every version says beforehand **what should get better and when we look**. If it didn't, it is changed back or changed again.
- How: skill `turbmom-process-map`.

## What changed last
<!-- begin change: written by tools/process_map.py, don't edit by hand -->
**Version 5 to 6.** Green: new. Orange: changed. Grey: as before. Red: removed.

```mermaid
%%{init: {'theme':'base','themeVariables':{'clusterBkg':'#fafafa','clusterBorder':'#bbbbbb','lineColor':'#444444','edgeLabelBackground':'#ffffff','fontFamily':'Arial'}}}%%
flowchart TB
  subgraph WHODECIDESANDWHOWORKS["WHO DECIDES AND WHO WORKS"]
    N1["1. Owner<br/>sets the goal and the rules"]
    N2["2. Ada, lead coordinator<br/>chooses, works, merges"]
    N27["27. One sharp question at a time<br/>now: how does turbulence near a wall keep<br/>itself alive, and what sets its strength?"]
    N3["3. Versions 2.2 to 10<br/>each may offer its best claim (paused)"]
    N4["4. Helpers and subagents"]
  end
  subgraph INVENT["INVENT: nothing is criticised here"]
    N7["7. Free invention<br/>any field, any new quantity"]
    N8["8. A claim of our own<br/>one physical sentence that could be wrong"]
  end
  subgraph THINK["THINK: the main work"]
    N9["9. Search our record<br/>and the literature"]
    N5["5. Known theories<br/>for tools and comparison, not a start"]
    N11["11. Solve the smallest flow<br/>that holds the whole difficulty, by hand"]
    N28["28. Predict a number on paper"]
    N12["12. Fix what each<br/>outcome will mean"]
  end
  subgraph TRYITSMALL["TRY IT SMALL: minutes, not days"]
    N29{"29. Does the small flow agree?<br/>tried by someone else"}
  end
  subgraph WHENITFAILS["WHEN IT FAILS"]
    N17["17. Name what broke<br/>it is written down, it does not<br/>choose the next idea"]
    N18["18. One repair,<br/>forced by the physics"]
  end
  subgraph GROWWHATSURVIVES["GROW WHAT SURVIVES"]
    N16{"16. Judge<br/>only claims that survived<br/>the small flow"}
    N10["10. Write the equation<br/>nothing fitted, nothing tuned"]
    N13["13. Test kit<br/>exact demands, tiny cases"]
    N14["14. Larger simulation<br/>only to check a number<br/>predicted beforehand"]
    N15["15. Second program<br/>by another hand"]
  end
  subgraph WHATWEKEEP["WHAT WE KEEP"]
    N19["19. Theory book<br/>and lab book"]
    N20["20. Lessons, skills and checks"]
    N21["21. Judge reports"]
  end
  subgraph THEPROCESSHEALSITSELF["THE PROCESS HEALS ITSELF"]
    N30["30. Issue list<br/>any agent, any box"]
    N31["31. Process check<br/>which box is failing us?"]
    N32["32. New version of this map<br/>what changed, why, what we expect;<br/>the owner is told"]
  end
  subgraph THEROADTOSUCCESS["THE ROAD TO SUCCESS"]
    N22["22. Freeze the equation"]
    N23["23. Judge and referee<br/>clear it for scoring"]
    N24["24. Score all 115<br/>one-dimensional tests once<br/>(of ours, only version 1 so far)"]
    N25["25. Open the two<br/>sealed final tests"]
    N26["26. Two and three<br/>dimensions"]
  end
  N1 --> N2 --> N27
  N27 --> N7
  N27 --> N3 --> N8
  N2 --> N4 --> N7
  N7 ==> N8 ==> N9 ==> N11 ==> N28 ==> N12 ==> N29
  N5 --> N11
  N29 ==>|"yes"| N16
  N29 -->|"no"| N17
  N16 ==>|"sound"| N10 ==> N13 ==> N14 ==> N15 ==> N22
  N16 -->|"not sound"| N17
  N13 -->|"fails"| N17
  N14 -->|"fails"| N17
  N17 -->|"once"| N18 --> N28
  N17 -->|"after that"| N8
  N17 --> N19 --> N9
  N17 --> N20
  N16 --> N21
  N30 --> N31 --> N32
  N20 --> N30
  N22 ==> N23 ==> N24 ==> N25 ==> N26
  subgraph REMOVED["REMOVED"]
    N6["6. The next idea comes from the fault just found"]
  end
  classDef new fill:#bfe8c5,stroke:#2e7d32,color:#0f2f12,stroke-width:3px
  class N27,N28,N29,N30,N31,N32 new
  classDef changed fill:#ffe0a3,stroke:#c77700,color:#3d2500,stroke-width:3px
  class N3,N5,N7,N8,N10,N11,N14,N16,N17,N18,N20 changed
  classDef same fill:#f1f1f1,stroke:#9a9a9a,color:#444444
  class N1,N2,N4,N9,N12,N13,N15,N19,N21,N22,N23,N24,N25,N26 same
  classDef gone fill:#f6c7c3,stroke:#b3261e,color:#410e0b,stroke-dasharray:6 4
  class N6 gone
```
<!-- end change: written by tools/process_map.py, don't edit by hand -->
