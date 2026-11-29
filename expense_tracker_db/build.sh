#!/bin/bash

# Global Constants
declare -r SRC_DIR="src"
declare -r TESTS_DIR="tests"
declare -r DB_DIR="database"
declare -r CONFIG_FILE="config/expense_tracker_app_config.yaml"

# Tools A list of required tools. Edit as required.
declare -r TOOLS="git python pipenv mysql"

# Global Variables 
declare _confirm=1

check_tools() {
   echo "Checking for required tools..."
   for tool in $TOOLS
   do 
       command -v $tool &> /dev/null && \
       ([ $_confirm -eq 1 ] && echo "$tool: OK" || true) || \
       (echo "$tool: MISSING"; exit 1);
    done 
}

display_usage() {
   echo
   echo " Usage: "
   echo "   ./`basename $0` [ no argument | --checktools | --help | "
   echo "                --install | --runmain | --runtests | "
   echo "                --dropdb | --createdb | --initdb ] "
   echo
   echo " Examples: "
   echo "    $0                  # Default: --checktools and --help"
   echo "    $0 --checktools     # Check for required tools"
   echo "    $0 --help           # Show this message"
   echo "    $0 --install        # pipenv install && install --dev"
   echo "    $0 --runmain        # pipenv run python $SRC_DIR/main.py -c $CONFIG_FILE"
   echo "    $0 --runtests       # pipenv run pytest $TESTS_DIR/"
   echo "    $0 --dropdb         # Drop the database and database user"
   echo "    $0 --createdb       # Create the database, user, tables, test data"
   echo "    $0 --initdb         # --dropdb then --createdb"
   echo
}

default_action() {
   check_tools
   display_usage 
}

runtests() {
   pipenv run pytest $TESTS_DIR/
}

runmain() {
   if [[ "$OSTYPE" == "msys"* ]]; then
       pipenv run python $SRC_DIR/main.py -c $CONFIG_FILE
   else
       pipenv run python3 $SRC_DIR/main.py -c $CONFIG_FILE
   fi
}

install() {
   pipenv install --dev
   pipenv install
}

drop_database() {
   bash $DB_DIR/drop_database.sh
}

create_database() {
   bash $DB_DIR/create_database.sh
}

process_arguments() {
   case $1 in
       --help) # Display usage and help screen
           display_usage
           ;;
       --checktools) # Verify required tools are installed
           check_tools
           ;;
       --runtests) # Run all tests
           runtests
           ;;
       --runmain) # Run application
           runmain
           ;;
       --install) # Install all packages listed in Pipfile
           install
           ;;
       --dropdb) # Drop the database
           drop_database
           ;;
       --createdb) # Create the database
           create_database
           ;;
       --initdb) # Drop and re-create the database
           drop_database
           create_database
           ;;
       *)
           default_action
   esac 
}

main(){
   process_arguments "$1"
   exit 0
}

# Call main() with all command-line arguments
main "$@"