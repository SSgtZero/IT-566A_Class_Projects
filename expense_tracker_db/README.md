# Expense Tracker APP

IT 566-A, Chapters 23 and 24. A console app to enter, filter, and print expenses. Expenses can be saved to and opened from a JSON file, a MySQL database, or both, and exported to CSV for Microsoft Excel.

## Setup

1. Start MySQL in MAMP.
2. Install packages: `./build.sh --install`
3. Create the database: `./build.sh --initdb`

## Run

`./build.sh --runmain`

## Database Scripts

- `./build.sh --dropdb` drops the database and user
- `./build.sh --createdb` creates the database, user, tables, and test data.