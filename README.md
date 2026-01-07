# Learn Streamlit

A comprehensive learning project documenting the journey of mastering Streamlit through hands-on examples. This repository contains progressive chapters, each focusing on different Streamlit features and concepts.

## 📚 Project Structure

```
learn-streamlit/
├── chapter_one.py                      # Basic Streamlit components
├── chapter_two.py                      # Interactive widgets
├── chapter_three.py                    # Layout and media elements
├── chapter_four.py                     # Data handling and visualization
├── chapter_five.py                     # API integration
├── assignment_ch_two_age_calculator.py # Practice assignment
└── README.md                           # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Streamlit
- pandas
- requests

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd learn-streamlit

# Install dependencies
pip install streamlit pandas requests
```

### Running the Apps

```bash
# Run any chapter
streamlit run chapter_one.py
streamlit run chapter_two.py
# ... and so on
```

## 📖 Chapter Breakdown

### Chapter One: Basic Streamlit Components
**File:** [chapter_one.py](chapter_one.py)

**Topics Covered:**
- `st.title()` - Creating page titles
- `st.subheader()` - Adding subheadings
- `st.text()` - Displaying plain text
- `st.write()` - Multi-purpose display function
- `st.selectbox()` - Creating dropdown menus
- `st.text_area()` - Multi-line text input
- `st.button()` - Interactive buttons
- `st.success()` - Success message boxes

**What It Does:**
Creates a simple AI model selector interface where users can choose from different models and interact with a text area for messaging.

---

### Chapter Two: Interactive Widgets
**File:** [chapter_two.py](chapter_two.py)

**Topics Covered:**
- `st.button()` - Action triggers
- `st.selectbox()` - Dropdown selection
- `st.checkbox()` - Toggle additional information
- `st.text_area()` - User text input
- `st.radio()` - Single selection from multiple options
- `st.slider()` - Range value selection
- `st.number_input()` - Numeric input with constraints
- `st.date_input()` - Date picker widget
- Conditional rendering with `if` statements

**What It Does:**
Demonstrates various input widgets and how to handle user interactions. Shows how to display information conditionally based on checkbox state and capture multiple types of user input.

---

### Chapter Three: Layout and Media Elements
**File:** [chapter_three.py](chapter_three.py)

**Topics Covered:**
- `st.columns()` - Creating multi-column layouts
- `st.image()` - Displaying images from URLs
- `st.video()` - Embedding video content
- `st.sidebar` - Sidebar navigation and inputs
- `st.expander()` - Collapsible content sections
- `st.markdown()` - Markdown formatting with emojis
- `st.latex()` - Mathematical equations
- `st.code()` - Code block display with syntax highlighting
- `st.json()` - JSON data visualization
- Layout containers (`with` statements)

**What It Does:**
Showcases advanced layout techniques including side-by-side columns, sidebar navigation, expandable sections, and various content display formats (images, videos, code, math equations).

---

### Chapter Four: Data Handling and Visualization
**File:** [chapter_four.py](chapter_four.py)

**Topics Covered:**
- `st.file_uploader()` - CSV file upload functionality
- `pd.read_csv()` - Reading CSV data with pandas
- `st.dataframe()` - Interactive data table display
- `df.describe()` - Statistical summaries
- `df.dtypes` - Data type inspection
- `df.isnull().sum()` - Missing value analysis
- `df.value_counts()` - Value distribution
- `df.corr()` - Correlation matrix (numeric columns only)
- `df.select_dtypes()` - Filtering columns by data type
- `st.sidebar.checkbox()` - Toggle display sections
- `st.cache_data.clear()` - Cache management
- `st.rerun()` - App rerun functionality
- Data filtering with conditionals

**What It Does:**
Creates a comprehensive CSV data viewer with:
- File upload capability
- Multiple data analysis views (preview, statistics, data types, missing values, correlations)
- Sidebar controls to toggle different sections
- City-based data filtering
- Clear data functionality

**Key Features:**
- Handles mixed data types safely (filters to numeric columns for correlation)
- Provides multiple perspectives on uploaded data
- User-controlled visibility of analysis sections

---

### Chapter Five: API Integration
**File:** [chapter_five.py](chapter_five.py)

**Topics Covered:**
- `requests.get()` - Making HTTP API calls
- Working with JSON responses
- `st.number_input()` - Numeric input with step increments
- `st.selectbox()` - Currency selection
- Error handling with status codes
- `st.success()` and `st.error()` - User feedback messages
- Real-time data fetching

**What It Does:**
Creates a live currency converter that:
- Accepts an amount in INR (Indian Rupees)
- Allows selection of target currency (USD, EUR, GBP, etc.)
- Fetches real-time exchange rates from an external API
- Performs currency conversion calculations
- Displays results or error messages

**API Used:** [ExchangeRate-API](https://www.exchangerate-api.com/)

---

### Assignment: Age Calculator (Chapter Two Practice)
**File:** [assignment_ch_two_age_calculator.py](assignment_ch_two_age_calculator.py)

**Topics Applied:**
- `st.date_input()` - Date selection with constraints
- Date calculations using Python's `datetime` module
- Age calculation logic (handling leap years)
- `st.button()` - Triggering calculations
- `st.slider()` - Dynamic slider based on calculated value
- Variable scope handling with `locals()`

**What It Does:**
A practical application that calculates a user's age based on their date of birth. Features include:
- Date picker with historical range (1900 to today)
- Accurate age calculation considering month and day
- Interactive slider showing the calculated age
- Clean, user-friendly interface

---

## 🎯 Learning Objectives

By working through these chapters, you'll learn:

1. **Chapter 1**: Foundation of Streamlit apps and basic UI components
2. **Chapter 2**: User input handling and widget interactions
3. **Chapter 3**: Advanced layouts, media integration, and content organization
4. **Chapter 4**: Data manipulation, analysis, and visualization with pandas
5. **Chapter 5**: External API integration and real-world data fetching

## 🛠️ Key Streamlit Concepts

- **Reactive Programming**: Streamlit reruns the script on every user interaction
- **State Management**: Understanding how Streamlit handles widget states
- **Layout Design**: Creating intuitive UIs with columns, sidebars, and expanders
- **Data Handling**: Working with DataFrames and file uploads
- **External Integration**: Connecting to APIs and displaying live data

## 📝 Notes

- Each chapter builds upon concepts from previous chapters
- Code is commented for clarity and learning purposes
- Examples use real-world scenarios (AI models, data analysis, currency conversion)
- Error handling is demonstrated in later chapters

## 🤝 Contributing

This is a personal learning project, but feel free to fork and adapt for your own learning journey!

## 📄 License

This project is open source and available for educational purposes.

---

**Happy Learning! 🎓**