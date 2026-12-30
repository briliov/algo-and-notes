class UserInput:
    """Include staticmethods, that shows user input examples."""

    @staticmethod
    def func_input() -> None:
        """Getting user input with using func input().

        Showing usage with using promt and without it.
        Func input() automatic deleted "\n" in user input.
        """
        # Input example with «prompt»
        example_1 = input("Enter new value:")
        # Input example withot «prompt»
        example_2 = input()

    @staticmethod
    def file_read() -> None:
        """Getting data from file using context manager.

        Showing usage with using methods: read(), readline(), readline()
        """
        with open("new_file.txt", "r") as file:
            # Returns all data as one line
            stokes: str = file.read()
            # Returns all lines ass list of stokes[str]
            stroke: str = file.readline()
            # Returns next stoke as str value
            stroke: list[str] = file.readlines()

    @staticmethod
    def sys_input() -> None:
        """Getting data from user input, without promt and deleting "\n"."""
        import sys
        # Return stoke in format "...\n" where "\n" is adding because of
        # press ENTER key.
        stroke = sys.stdin.readline()
        # Using .rstrip() method of STR object deleting all not nessesary
        # spaces
        stroke = sys.stdin.readline().rstrip()
