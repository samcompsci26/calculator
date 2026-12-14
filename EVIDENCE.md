# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 88b3c403c1dfe649776dc295544e923081a54363

- Reused lab files, tests and examples: calculator.py check.sh Dockerfile exam.uraz math_exam.py README.md REQUIREMENTS.md requirements-dev.txt run.sh test_calculator.py ci.yml release.yml
- Feature branch and PR: [name: coursework, (https://github.com/samcompsci26/calculator/pull/4) /]
- Self-review: [check what i have to stage]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R number 6, test_calculator.py/ function power()]
- Expected result and actual failure: [expected result is test to fail since the function wasn't yet created]
- Before/fix commits: [7fd8a62c8c0db60d2ab3a00dd075450dc5b065b0]
- Failing/passing local runs: [python3 -m pytest -v
, outcomes (FAILED test_calculator.py::test_power - NameError: name 'power' is not defined) and saved log paths (.pytest_cache/v/cache/lastfailed)]
- Failing/passing CI runs: [https://github.com/samcompsci26/calculator/pull/7, matching commit hashes (7fd8a62c8c0db60d2ab3a00dd075450dc5b065b0)and saved files in evidence (calculator.py and test_calculator.py)/]
- CI diagnosis: [pull request, Ubuntu 26.04.1, tests, Step 2 coursework, and (FAILED test_calculator.py::test_power - NameError: name 'power' is not defined)]
- Cause and implementation fix: [caused by the function not being delcared in calculator.py so i needed to create the function then import it into test_calculator.py and merge them to main.]

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
