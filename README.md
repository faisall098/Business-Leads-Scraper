# Business Leads Scraper

A Python web scraper that collects business information from Google Maps and exports the results to an Excel file.

## Features

- Scrapes business listings from Google Maps
- Collects business names
- Collects ratings
- Collects business categories
- Collects addresses
- Collects phone numbers
- Collects business descriptions
- Supports a user-defined target number of leads
- Automatically scrolls through search results
- Removes duplicate business links
- Extracts detailed information from individual business pages
- Exports leads to an Excel file
- Formats Excel columns for better readability
- Interactive command-line menu
- Handles invalid menu choices
- Uses `.gitignore` to keep generated files and cache files out of Git

## Technologies Used

- Python
- Playwright
- OpenPyXL
- Google Maps
- Regular Expressions
- urllib.parse
- Git
- GitHub

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/faisal1098/Business-Leads-Scraper.git
```

### 2. Open the project folder

```bash
cd Business-Leads-Scraper
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

### 4. Install Playwright browsers

```bash
playwright install
```

## Usage

Run the program:

```bash
python main.py
```

The program will display a menu:

```text
1. Start Scraping
2. Exit
```

Choose `1` to start scraping.

Enter the business type, location, and target number of leads when prompted.

Example:

```text
Business type: Gym
Location: London Bridge
Target count: 10
```

## Project Structure

```text
Business-Leads-Scraper/
│
├── main.py
├── scraper.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    └── screenshots/
```

## Output

After scraping, the program creates:

`business_leads.xlsx`

The Excel file contains:

- Business Name
- Rating
- Category
- Address
- Phone Number
- Description

The generated Excel file is excluded from Git using `.gitignore`.