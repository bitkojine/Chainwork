# Sample review

This example uses a fictional Node.js command line project. The terminal output below illustrates what a customer report would capture.

**Agreed milestone** · Run `npm start` from a fresh Linux checkout and see the sample report print to the terminal.

**Environment** · Node.js 22, npm 10. The example project includes a committed `package-lock.json` and an `examples/sample.csv` fixture.

## Findings

1. The README starts with `npm start`, which fails in a fresh checkout with `Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'csv-parse'`. Adding `npm ci` before the start command installs dependencies from the committed lockfile.
2. After installation, `npm start` fails with `Usage: report <input.csv>`. It needs a path to a CSV file. Passing the included fixture gives contributors a first run they can reproduce with the checkout alone.

## Proposed README replacement

Use Node.js 22. From the repository root, install the locked dependencies and run the report against the included example:

```sh
npm ci
npm start -- examples/sample.csv
```

The example command should exit with status 0 and print:

```text
Processed 3 rows
```

## Handoff

Update the quickstart with the commands above. In an actual review, Chainwork records the exact commit and terminal output, specifies which steps ran successfully, and flags any remaining blocker.
