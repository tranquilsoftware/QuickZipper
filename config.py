"""
QuickZipper Configuration Settings
"""

# Maximum file size in MB
MAX_FILE_SIZE_MB = 256

# Compression level (0-9)
# 0 = No compression (fastest, largest file)
# 1-3 = Low compression (fast, larger files)
# 4-6 = Balanced compression (good speed/size tradeoff)
# 7-9 = High compression (slower, smallest files)
COMPRESSION_LEVEL = 6

# Default password (empty = no password)
DEFAULT_PASSWORD = ""

# Output directory (empty = same as source)
OUTPUT_DIR = ""

# Directories to exclude from zip
EXCLUDE_DIRS = [
    # Web development
    'node_modules',
    'dist',
    '.next',
    'build',
    'public',
    
    # C++
    'libs',
    'cmake-build-debug',
    
    # Python
    '__pycache__',
    '.venv',
    'venv',
    'env',
    '.pytest_cache',
    
    # Version control
    '.git',
    '.github',
    
    # IDE
    '.idea',
    '.vscode',
    '.vs',
    
    # OS/Temp
    '.DS_Store',
    'temp',
    'tmp',
    'cache',
]

# File extensions to exclude
EXCLUDE_EXTENSIONS = [
    # Images (often large and already on server)
    '.png', '.jpg', '.jpeg', '.gif', '.bmp', 
    '.tiff', '.webp', '.svg', '.ico',
    
    # Videos/Audio
    '.mp4', '.avi', '.mov', '.mp3', '.wav',
    
    # Archives
    '.zip', '.rar', '.7z', '.tar', '.gz',
    
    # Temporary files
    '.tmp', '.temp', '.log', '.bak',
    
    # Python compiled
    '.pyc', '.pyo', '.pyd',
    
    # OS files
    '.DS_Store', '.thumbs.db',
]