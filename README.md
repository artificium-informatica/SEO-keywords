# SEO Keyword & Meta Generator

A Python-based tool that automatically generates SEO-optimized content including keywords, meta titles, meta descriptions, and H1 headers using OpenAI's API. Scales efficiently so can be used for just a few or +1000s of items. Perfect for e-commerce product pages and content optimization.

## Features

- 🤖 AI-powered SEO content generation using OpenAI GPT LLM
- 📊 Batch processing from CSV files
- 🌍 Multi-language support (Polish and English)
- 📝 Structured output with keyword, meta title, meta description, and H1
- 📁 Excel-compatible CSV output with proper encoding
- ⚙️ Configurable prompts for different use cases

## Requirements

- Python 3.10 or higher
- OpenAI API key

## Installation

### Step 1: Install Python

1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, make sure to check "Add Python to PATH"
3. Verify installation by opening PowerShell and typing:
   ```powershell
   python --version
   ```

### Step 2: Set Up the Project

#### Option A: Clone with Git (Recommended)

1. Install Git from [git-scm.com](https://git-scm.com/downloads) if you haven't already
2. Open PowerShell and navigate to where you want the project:
   ```powershell
   cd "C:\path\to\your\projects"
   ```
3. Clone the repository:
   ```powershell
   git clone https://github.com/artificium-informatica/SEO-keywords.git
   ```
4. Navigate into the project folder:
   ```powershell
   cd SEO-keywords
   ```

#### Option B: Download ZIP

1. Visit [https://github.com/artificium-informatica/SEO-keywords](https://github.com/artificium-informatica/SEO-keywords)
2. Click the green "Code" button
3. Select "Download ZIP"
4. Extract the ZIP file to your desired location
5. Open PowerShell and navigate to the extracted folder:
   ```powershell
   cd "C:\path\to\extracted\SEO-keywords"
   ```

#### Continue Setup

After cloning or downloading, continue with:

2. Create a virtual environment:
   ```powershell
   python -m venv .venv
   ```

3. Activate the virtual environment:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

4. Install required packages:
   ```powershell
   pip install -r requirements.txt
   ```

### Step 3: Configure API Key

1. Create a file named `.env.local` in the project folder
2. Add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
3. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

## Usage

### Prepare Your Input File

Create an `input.csv` file with two columns separated by semicolons:
- **Column 1**: Page name or product name
- **Column 2**: Page content or product description

Example:
```csv
"Product Name";"Product description and details here..."
"Another Product";"Another product description..."
```

### Customize Prompts

Edit the `MESSAGE_PROMPT_PL` or `MESSAGE_PROMPT_EN` variables in `generateseo.py` to adjust the AI's instructions for your specific needs.



### Run the Generator

1. Make sure your virtual environment is activated
2. Run the script:
   ```powershell
   python generateseo.py
   ```

3. The tool will process each row and create `output.csv` with four columns:
   - Keyword
   - Meta Title
   - Meta Description
   - H1 Header

### Open Results in Excel

Simply double-click `output.csv` to open it in Excel. The file uses UTF-8 encoding with BOM for proper character display.


## Configuration

### Change Language

Edit `generateseo.py` and modify line 80 to use English prompts:
```python
sentence = MESSAGE_PROMPT_EN.format(page_name=page_name, page_content=page_content)
```

### Change LLM Model

By default, the tool uses `gpt-4o-2024-08-06`. You can change this by modifying LLM_MODEL in line 13 of `generateseo.py`.



## File Structure

```
SEO keywords/
├── generateseo.py          # Main script
├── input.csv               # Your input data
├── output.csv              # Generated results
├── .env.local              # API key configuration
├── requirements.txt        # Python dependencies
├── requirements-dev.txt    # Development dependencies
├── .gitignore             # Git ignore rules
├── pyproject.toml         # Code quality tools config
└── README.md              # This file
```

## Code Quality Tools

The project includes several code quality tools:

- **Black**: Code formatter
- **isort**: Import sorter
- **flake8**: Style guide enforcement
- **pylint**: Code linter
- **mypy**: Static type checker

To use them:
```powershell
# Format code
black generateseo.py

# Check code style
flake8 generateseo.py

# Run linter
pylint generateseo.py
```

## Troubleshooting

### "OPENAI_API_KEY not found" error
- Make sure `.env.local` file exists in the project folder
- Check that your API key is correctly set in `.env.local`

### Encoding issues in Excel
- The tool uses UTF-8 with BOM specifically for Excel compatibility
- If characters display incorrectly it means that most likely Excel modified source csv file and used non UTF-8 encoding.
- IMPORTANT! Before making modifications of any csv files in Excel make sure these files are encoded in UTF-8 with BOM! There are several methods to accomplish it. Ask ChatGPT and pick the method of your choice.


### "Command not found" errors
- Make sure Python is added to your system PATH
- Try restarting PowerShell after Python installation

### Virtual environment issues
- On Windows, you may need to enable script execution:
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Credits

**Provided by:** [Artificium Informatica](https://artificiuminformatica.pl)

This tool was created to help businesses optimize their online content with AI-powered SEO suggestions.

## Support

For questions or support, please email us at [contact@artificiuminformatica.pl](mailto:contact@artificiuminformatica.pl) or visit [artificiuminformatica.pl](https://artificiuminformatica.pl)
