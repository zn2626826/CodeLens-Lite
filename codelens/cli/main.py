from codelens.git_ops.repo_manager import RepoManager


def main():

    print("================================")
    print("         CODELENS LITE")
    print("================================")

    manager = RepoManager()

    repo_url = input("Enter GitHub Repository URL: ")

    repo_path = manager.clone_repository(repo_url)

    if repo_path:
        print("\n1. Pull Updates")
        print("2. List Branches")

        choice = input("Choose an option: ")

        if choice == "1":
            manager.pull_updates(repo_path)

        elif choice == "2":
            manager.list_branches(repo_path)

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
