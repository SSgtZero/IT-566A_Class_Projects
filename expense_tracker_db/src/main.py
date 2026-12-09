"""Entry point for the Expense Tracker Application."""

from argparse import ArgumentParser

import yaml

from expense_tracker.presentation_layer.console_ui import ConsoleUI


def main():
    """Entry point."""
    args = configure_and_parse_commandline_arguments()
    with open(args.configfile, 'r') as f:
        config = yaml.safe_load(f)
    ui = ConsoleUI(config)
    ui.start()


def configure_and_parse_commandline_arguments():
    """Configure and parse command-line arguments."""
    parser = ArgumentParser(
        prog='main.py',
        description='Start the Expense Tracker App with a configuration file.')
    parser.add_argument('-c', '--configfile',
                        help='Configuration file to load.',
                        required=True)
    return parser.parse_args()


if __name__ == '__main__':
    main()