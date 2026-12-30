import sys

from ascicle.commands.colour_chart import print_colour_chart
from ascicle.commands.example_menu import open_example_menu, play_example
from ascicle.commands.greeting import greet
from ascicle.commands.help_page import print_help_page


def main():
    command = " ".join(sys.argv[1:])
    is_greeting_wanted = command == "" or command.startswith("--frame")
    if is_greeting_wanted:
        greet()
    elif command == "colours":
        print_colour_chart()
    elif command == "examples":
        open_example_menu()
    elif command.startswith("examples "):
        play_example(command.removeprefix("examples "))
    elif command in ("help", "--help", "-h"):
        print_help_page()
    else:
        sys.exit(f'There is no command called "{command}". See them all with: ascicle help')


if __name__ == "__main__":
    main()
