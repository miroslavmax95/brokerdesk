git -# Git, only what you need today

Git saves snapshots (commits) of your project. GitHub stores a copy online.
Install from git-scm.com, restart PyCharm, check with `git --version`.

Once per computer:

    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"

First snapshot:

    git init -b main              start tracking this folder
    git status                    what changed? (run it often)
    git add .                     choose what goes in the snapshot
    git commit -m "Initial project"
    git log --oneline             list of snapshots

Put it online: create an EMPTY repo on github.com (no README), then:

    git remote add origin https://github.com/YOUR_USER/brokerdesk.git
    git push -u origin main

Branches and pull requests come with your next tickets.
