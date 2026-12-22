# Contributing

Start with a case you encountered in a real application. Search open issues
and pull requests first. Describe the format, smallest original example,
actual output and expected result. Remove secrets and personal information.
Use invented sample strings when reproducing a problem from another project.

## Useful areas to investigate

- Literal braces in Python format strings can trigger false positives.
  Propose an opt-in parser with tests for escaped braces and format specs.
- Some Android projects export positional printf variables to JSON.
  Compare reordered arguments and distinguish escaped percent signs.
- Nested catalogs can overwhelm reviewers. Design filtering by JSON Pointer
  prefix with tests for escaped keys and sibling paths.
- Test the documented commands on another platform. If a step fails,
  document a reproducible fix and the environment where it works.

Discuss larger changes before implementation. Keep each PR focused on one
problem, include regression tests, and run python -m unittest -v.
Include before and after output and explain any behavior changes.
Keep the default mode offline and dependency-free. Follow upstream contribution
rules when reporting findings elsewhere. Never bulk-submit generated fixes.
