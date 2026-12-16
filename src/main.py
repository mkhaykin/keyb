from src.domain.service import Service
from ui.app import MainApplication


def main() -> None:
    repo = Service()

    app = MainApplication(repository=repo)
    app.mainloop()


if __name__ == "__main__":
    main()
