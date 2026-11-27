# Simple Python Calculator

A beginner-friendly command-line calculator with addition and subtraction.
It uses only Python's standard library.

## Run with Python

1. Install Python 3.12 or newer.
2. Open a terminal in the `Calculator` folder.
3. Run:

   ```text
   python app.py
   ```

4. Choose `1` for addition or `2` for subtraction, then enter two numbers.
   For example, choose `1`, enter `8`, and then enter `3` to see `11`.

`requirements.txt` is included for a consistent project layout. There are no
third-party packages to install.

## Git version-control demonstration

Run these commands from the `Calculator` folder. Each feature branch starts
from `main`; merging the branches brings both operations into `main`.

```text
git init
git branch -M main
git add .
git commit -m "Create calculator project"

git switch -c feature-addition
```

Add the addition function and its menu handling to `app.py`, then save and
commit that feature:

```text
git add app.py
git commit -m "Add calculator addition"
git switch main
git merge --no-ff feature-addition -m "Merge addition feature"
```

Create the second feature branch from the updated `main`. Add the subtraction
function and its menu handling to `app.py`, then commit and merge it:

```text
git switch -c feature-subtraction
git add app.py
git commit -m "Add calculator subtraction"
git switch main
git merge --no-ff feature-subtraction -m "Merge subtraction feature"
```

Command guide:

- `git init` starts a Git repository in this folder.
- `git branch -M main` names the current branch `main`.
- `git add .` stages project files for a commit; `git add app.py` stages only
  the application file.
- `git commit -m "..."` saves the staged changes with a descriptive message.
- `git switch -c NAME` creates a branch and switches to it.
- `git switch main` returns to the main branch.
- `git merge --no-ff NAME -m "..."` merges a branch and records a visible
  merge commit.

To see the branches and commit/merge history:

```text
git branch
git log --oneline --graph --all
```

## Prepare and push to GitHub

Create an empty GitHub repository named `Calculator`, then replace
`YOUR-USERNAME` below with your GitHub username:

```text
git remote add origin https://github.com/YOUR-USERNAME/Calculator.git
git remote -v
git push -u origin main
git push -u origin feature-addition
git push -u origin feature-subtraction
```

- `git remote add origin URL` saves the GitHub repository address as `origin`.
- `git remote -v` displays the saved remote address.
- `git push -u origin BRANCH` uploads a branch; `-u` remembers its upstream
  so later pushes can use `git push`.

## Build and run with Docker

Install and start Docker Desktop first. Run these commands from the
`Calculator` folder:

```text
docker build -t calculator:latest .
docker run -it --rm calculator:latest
```

- `docker build` reads the `Dockerfile` and packages the app into an image.
  `-t calculator:latest` gives the image a name and tag; `.` uses this folder
  as the build context.
- `docker run -it --rm` starts an interactive container so you can enter
  calculator choices and numbers. `--rm` removes the container after it exits.

## Export and import the Docker image

```text
docker image save -o calculator.tar calculator:latest
docker image load -i calculator.tar
```

- `docker image save` exports the image into `calculator.tar`.
- `docker image load` imports that image archive into Docker. The image can
  then be started again with `docker run -it --rm calculator:latest`.

The archive is excluded from Git by `.gitignore`.
