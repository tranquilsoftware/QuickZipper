# QuickZipper

A fast, configurable directory compression tool that excludes unnecessary files and directories. Perfect for backing up web distributions, project folders, and more while skipping large assets that are already deployed.

## 📁 Project Structure

1. **`config.py`** - Highly configurable settings file with your requested exclude patterns
2. **`quickzipper.py`** - Main application with modular design and CLI interface  
3. **`requirements.txt`** - Dependencies (uses only Python standard library)
4. **`README.md`** - Comprehensive documentation with examples
5. **`example_usage.py`** - Demonstrates programmatic usage

## 🔧 Key Features

- 🚀 **Fast compression** with configurable compression levels
- 🎯 **Smart filtering** - excludes images (.png, .jpg, etc.), build artifacts (node_modules, __pycache__), and temp files by default
- 🔒 **Password protection** - standard zip encryption support
- ⚙️ **Configurable** - easy to modify exclusion patterns in `config.py`
- 🗂️ **Modular design** - can be used as CLI tool or imported as a module
- 📝 **Detailed logging** - shows what's being excluded and why

## 🚀 Quick Usage

```bash
# Basic usage - zip a dist folder (excludes .png, .jpg, etc. by default)
python quickzipper.py ./dist

# Custom output name
python quickzipper.py ./my-website/dist -o website_backup

# With password protection
python quickzipper.py ./project -p mypassword

# Verbose output to see what's being excluded
python quickzipper.py ./dist --verbose
```

## 📦 Installation

No installation required! QuickZipper uses only Python's standard library.

**Requirements:**
- Python 3.6+
- No external dependencies

**Setup:**
1. Download all QuickZipper files to a directory
2. Configure `config.py` to match your needs
3. Run the tool on your directory

## 📄 Configuration

Edit `config.py` to customize what gets excluded:

### Exclude Directories
```python
EXCLUDE_DIRS = [
    'node_modules',    # Skip npm packages
    'dist',           # Skip build output when zipping source
    '__pycache__',    # Skip Python cache
    '.git',           # Skip git history
    # Add your own directories here
]
```

### Exclude File Extensions
```python
EXCLUDE_EXTENSIONS = [
    '.png', '.jpg', '.jpeg',  # Skip images (great for web dist folders)
    '.mp4', '.avi',           # Skip videos
    '.zip', '.rar',           # Skip existing archives
    '.log', '.tmp',           # Skip temporary files
    # Add your own extensions here
]
```

### Other Settings
```python
MAX_FILE_SIZE_MB = 256      # Skip files larger than this
COMPRESSION_LEVEL = 6       # 0-9, higher = better compression
DEFAULT_PASSWORD = ""       # Default password (empty = no password)
OUTPUT_DIR = ""            # Where to save zips (empty = same as source)
```

## 📚 Example Usage

### 🌐 Web Development
```bash
# Zip React/Vue/Angular dist folder (excludes images by default)
python quickzipper.py ./dist

# Zip entire project folder (excludes node_modules, .git, etc.)
python quickzipper.py ./my-react-app -o react_backup
```

### 📂 General Project Backup
```bash
# Python project (excludes __pycache__, .venv, etc.)
python quickzipper.py ./my-python-project

# C++ project (excludes build/, libs/, etc.)
python quickzipper.py ./my-cpp-project -o cpp_backup
```

### 🔐 With Password Protection
```bash
# Secure backup
python quickzipper.py ./sensitive-project -p secure123 -o secure_backup
```

## 📚 Use Cases

- **Web Deployment**: Zip distribution builds without large image assets
- **Project Backup**: Clean backups excluding build artifacts and dependencies  
- **Code Sharing**: Share projects without bloat (no node_modules, etc.)
- **Quick Archives**: Fast compression with smart defaults

## Command Line Options

```
usage: quickzipper.py [-h] [-o OUTPUT] [-p PASSWORD] [-v] source

positional arguments:
  source                Source directory to zip

options:
  -h, --help           Show help message
  -o, --output OUTPUT  Output filename (without .zip extension)
  -p, --password PASSWORD  Password for encryption
  -v, --verbose        Enable verbose logging
```

## Output

QuickZipper creates zip files with timestamps by default:
```
my-dist_20250927_143022.zip
```

Or use custom names:
```bash
python quickzipper.py ./dist -o website_v2
# Creates: website_v2.zip
```

## Logging

- **Default**: Shows progress and summary
- **Verbose** (`-v`): Shows every file being processed and why files are excluded
- **Debug**: Edit the code to set `logging.DEBUG` for maximum detail


### 📚 Programmatic Usage
```python
from core import QuickZipper

# Basic usage
zipper = QuickZipper()
result = zipper.zip_directory("./dist", output_name="my_backup")

# Custom settings
zipper = QuickZipper(
    exclude_dirs=['custom_dir'],
    exclude_extensions=['.custom'],
    max_size_mb=50
)
result = zipper.zip_directory("./project", password="secret")
```

## 📄 License

Free forever. Tranquil Software certified. ❤️

## 🤝 Contributing

Feel free to submit improvements, bug fixes, or feature requests!