# Daily exercises – Python functions, lists, and dictionaries

[Deutsch](README.md)

Work through the exercises in order. Start by writing functions, returning values, and filtering a list of numbers. Then create a dictionary and process a list containing several dictionaries.

1. **Define and call functions** – [Deutsch](01-funktionsaufrufe/task-de.md) · [English](01-funktionsaufrufe/task-en.md)
2. **Reuse return values** – [Deutsch](02-rueckgabewerte/task-de.md) · [English](02-rueckgabewerte/task-en.md)
3. **Process a list of numbers** – [Deutsch](03-zahlenfilter/task-de.md) · [English](03-zahlenfilter/task-en.md)
4. **Create and update a dictionary** – [Deutsch](04-dictionary/task-de.md) · [English](04-dictionary/task-en.md)
5. **Build a plant report** – [Deutsch](05-pflanzenbericht/task-de.md) · [English](05-pflanzenbericht/task-en.md)

## Live coding

[Function calls](unterricht/live/01-menu.py) · [Parameters and return values](unterricht/live/02-calc.py) · [Dictionary keys](unterricht/live/05-dict.py) · [Dictionaries in lists](unterricht/live/06-dict_list.py)

## Workflow

Open the WSL terminal and replace `<repository-URL>` with the URL of your GitHub repository.

```bash
git clone <repository-URL> ILP-25
cd ILP-25
git switch solution
code .
```

Complete the exercises on the prepared `solution` branch. To test an exercise, move into its directory in the terminal and run `python3 <filename>.py`. Compare your output with the example in the exercise.

Save your files. When you are done, run these commands from the repository directory.

```bash
git add .
git commit -m "Daily exercises"
git push -u origin solution
```
