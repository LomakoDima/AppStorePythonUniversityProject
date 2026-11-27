"""Report helper (not part of AppStore Manager).

Runs the unchanged main.py of the project with a list of menu inputs.
Every value passed to input() is printed after the prompt, so the
captured console text looks like an interactive session.

Usage: python -B run_menu.py <project_dir> <input1> <input2> ...
"""
import builtins
import os
import runpy
import sys

project_dir = os.path.abspath(sys.argv[1])
answers = sys.argv[2:]
sys.path.insert(0, project_dir)


def echo_input(prompt=""):
    value = answers.pop(0)
    print(prompt + value)
    return value


builtins.input = echo_input
runpy.run_path(os.path.join(project_dir, "main.py"), run_name="__main__")
