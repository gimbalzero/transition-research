# README diagrams

Each diagram is kept as Mermaid source (`.mmd`) and committed as a rendered PNG, because many Markdown viewers
show Mermaid blocks as plain code. After editing a `.mmd`, re-render it and commit both files:

    npx -p @mermaid-js/mermaid-cli mmdc -i NAME.mmd -o NAME.png -s 2 -b white

(In a cloud container, pass `-p pp.json` with `{"executablePath": "/opt/pw-browsers/chromium", "args": ["--no-sandbox", "--headless"]}`.)
