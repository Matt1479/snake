# Notes

## Table of Contents
- [Module vs Package, `__init__.py`](#module-vs-package-__init__py)
- [Git: Archiving, deleting and restoring branches](#git-archiving-deleting-and-restoring-branches)
- [Test Driven Development](#test-driven-development)

---

## Module vs Package, `__init__.py`

**Module**: Any Python file.

**Package**: Collection of modules.

**`__init__.py`**: Used to mark a directory as a Python package.

---

## Git: Archiving, deleting and restoring branches

- [StackOverflow](https://stackoverflow.com/questions/1307114/how-can-i-archive-git-branches)

To archive and delete a branch:

```bash
git tag archive/<branchname> <branchname>
git branch -D <branchname>
```

To restore the branch some time later:

```bash
git checkout -b <branchname> archive/<branchname>
```

---

## Test Driven Development

Test-driven development is a way of writing code that involves writing an automated unit-level test case that fails, then writing just enough code to make the test pass (then refactoring both the test code and the production code, and so on). Source: [wikipedia](https://en.wikipedia.org/wiki/Test-driven_development).

0. Write a failing test case, e.g.:
```py
def test_create_apple():
    apple = Apple((0, 0))
    assert apple.position == (0, 0)
```

1. Write code to pass the test, e.g.:
```py
class Apple:
    def __init__(self, position):
        self.position = position
```

2. Continue this process until your classes contain all the functionality required.
