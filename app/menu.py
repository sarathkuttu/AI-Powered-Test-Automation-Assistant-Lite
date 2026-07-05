class Menu:
    """Displays the application menu."""

    @staticmethod
    def display() -> str:

        print("\n" + "=" * 55)
        print(" AI-Powered Test Automation Assistant (Lite)")
        print("=" * 55)

        print("1. Generate Requirements")
        print("2. Generate Test Scenarios")
        print("3. Generate Test Cases")
        print("4. Generate Playwright Automation")
        print("5. Execute Playwright (Headless)")
        print("6. Execute Playwright (Headed)")
        print("7. AI Automation Agent")
        print("0. Exit")

        return input("\nEnter your choice: ").strip()