# Forge-CLI - a custom command line interface for private use only

### Forge-CLI is a private project aimed to teach me Python programming skills, with tools such as git(hub), nvim, tmux.

## Notes

### What have we learned?

1. Git(hub) Basics:
    
    Config:
    - First we setup Git's config: username, email, default editor, interpretation of crlf (carriage return line feed), (optionally) default branch: `git config --global user.name "John Doe"`, `git config --global user.email <email>`, `git config --global core.editor <editor>`, `git config --global core.autocrlf input` for Linux/macOS users. `core.autocrlf True` for Windows. To set a default branch (see below) to _main_: `git config --global init.defaultBranch main` 

    Local repository and local workflow:
    - We change working directory: `cd <working directory>`.
    - Then we create a local repository for git to track: `git init`.
    - Prepare for a snapshot by adding a specific file or all files in the working dir: `git add <filename>` or `git add .` for all files within the working directory.
    - See status of (un)tracked files: `git status`.
    - Once satisfied with the indexed (staged: git add) setup commit it for a snapshot: `git commit -m "<short descriptive message>"`
    - We create (or switch to if present) a branch with `git checkout -b <branch name>` (-b = create new branch if not present).
    - To find out in which branch we are currently working: `git branch -v` (-v = verbose: returns process info).


    Remote repository (Github):
    - Login to your Github and create a repository. Link it with `git remote add <custom nickname> <git@github.com:<username>/<repo>`
    - Confirm with `git remote -v`
    - To push local repository to remote repository type `git push -u <nickname of rep> <branch>` (-u = allows git to remember upstream).

2. Python Intro

    - We have learned to code a simple program that prompts the user to enter (input()) a name. If variable is empty (if statement) will reiterate (continue) the loop (while). If name (currently digits is allowed too) is not empty, print name with first character being capitalized. 

## Changelog

15 August 2025

- Added main.py with a simple greet. User is asked for input and entered name will be printed using title() method. If user enters empty name program will print an error.
- Added this README.md for documentation
- Added descriptive "What have we learned?" section.
