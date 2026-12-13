import os
from pathlib import Path
from git import Repo, GitCommandError


class RepoManager:

    def __init__(self):
        self.clone_directory = Path("cloned_repos")
        self.clone_directory.mkdir(exist_ok=True)

    def clone_repository(self, repo_url):

        try:
            if not repo_url.startswith(("https://github.com/", "git@github.com:")):
                print("Error: Please enter a valid GitHub URL.")
                return None

            repo_name = repo_url.rstrip("/").split("/")[-1]
            repo_name = repo_name.removesuffix(".git")

            destination = self.clone_directory / repo_name

            if destination.exists():
                print("Repository already exists!")
                return str(destination)

            print("Cloning repository...")

            Repo.clone_from(repo_url, str(destination))

            print("Repository cloned successfully!")
            print("Location:", destination)

            return str(destination)

        except GitCommandError as error:
            print("Git error:", error)
            return None

        except Exception as error:
            print("Error:", error)
            return None

    def pull_updates(self, repo_path):

        try:
            repo = Repo(repo_path)
            repo.remotes.origin.pull()
            print("Repository updated successfully!")

        except Exception as error:
            print("Pull error:", error)

    def list_branches(self, repo_path):

        try:
            repo = Repo(repo_path)

            print("Available branches:")

            for branch in repo.branches:
                print("-", branch.name)

        except Exception as error:
            print("Branch error:", error)
