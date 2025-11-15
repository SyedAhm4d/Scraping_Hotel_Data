# Real Estate Data Scraper & Form Filler

A Python web scraping project that automatically extracts rental property data from a Zillow-like website and populates a Google Form with the collected information.

## 🚀 Features

- **Web Scraping**: Extracts property prices, addresses, and listing links
- **Automated Form Filling**: Automatically submits data to Google Forms
- **Selenium Integration**: Handles dynamic web content and form interactions
- **Data Processing**: Cleans and formats scraped data

## 🛠️ Technologies Used

- **Python 3.x**
- **BeautifulSoup4** - HTML parsing and web scraping
- **Selenium** - Browser automation
- **Requests** - HTTP requests handling
- **ChromeDriver** - Chrome browser automation

## 📋 Prerequisites

Before running this project, make sure you have:

- Python 3.x installed
- Chrome browser installed
- ChromeDriver compatible with your Chrome version

## 🔧 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Day_53_Capstone_Project_WebScraping
```

2. Install required packages:
```bash
pip install beautifulsoup4 selenium requests
```

3. Download ChromeDriver:
   - Visit [ChromeDriver Downloads](https://chromedriver.chromium.org/)
   - Download the version matching your Chrome browser
   - Add ChromeDriver to your system PATH

## 🚀 Usage

1. Run the main script:
```bash
python main.py
```

2. The script will:
   - Scrape property data from the target website
   - Open a Chrome browser window
   - Navigate to the Google Form
   - Automatically fill and submit the form for each property

## 📊 Data Collected

The scraper extracts the following information for each property:
- **Address**: Property location
- **Price**: Monthly rent (cleaned format)
- **Link**: Direct link to the property listing

## ⚙️ Configuration

You can modify the following constants in `main.py`:
- `LINK_FORM`: Google Form URL for data submission
- `LINK_WEBSITE`: Target website for scraping property data

## 🤖 How It Works

1. **Data Extraction**: Uses BeautifulSoup to parse HTML and extract property information
2. **Data Cleaning**: Processes raw text to remove unwanted characters and formatting
3. **Browser Automation**: Uses Selenium to interact with the Google Form
4. **Form Submission**: Automatically fills form fields and submits data for each property

## 📝 Project Structure

```
Day_53_Capstone_Project_WebScraping/
├── main.py          # Main scraping and automation script
├── .gitignore       # Git ignore file
└── README.md        # Project documentation
```

## ⚠️ Important Notes

- This project is for educational purposes as part of the "100 Days of Python" course
- Ensure you comply with website terms of service when scraping
- The script includes delays to avoid overwhelming target servers
- Chrome browser window will remain open during execution (detach mode enabled)

## 🐛 Troubleshooting

**ChromeDriver Issues:**
- Ensure ChromeDriver version matches your Chrome browser version
- Verify ChromeDriver is in your system PATH

**Scraping Issues:**
- Check if the target website structure has changed
- Verify CSS selectors are still valid

## 📚 Learning Objectives

This project demonstrates:
- Web scraping with BeautifulSoup
- Browser automation with Selenium
- Data processing and cleaning
- Form automation and submission
- Integration of multiple Python libraries

## 📄 License

This project is part of educational coursework and is intended for learning purposes.

---

**Day 53 - 100 Days of Python Challenge** 🐍