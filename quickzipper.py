#!/usr/bin/env python3
"""
QuickZipper - Fast, configurable directory compression tool.
Compresses directories while excluding specified file types and directories.
"""

import os
import sys
import argparse
import zipfile
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Set, Optional, Tuple

# Import configuration
try:
    from config import (
        EXCLUDE_DIRS, EXCLUDE_EXTENSIONS, MAX_FILE_SIZE_MB, 
        COMPRESSION_LEVEL, DEFAULT_PASSWORD, OUTPUT_DIR
    )
except ImportError:
    print("Error: config.py not found. Please ensure config.py is in the same directory.")
    sys.exit(1)


class QuickZipper:
    """Main class for handling directory compression with filtering."""
    
    def __init__(self, 
                 exclude_dirs: List[str] = None, 
                 exclude_extensions: List[str] = None,
                 max_size_mb: int = MAX_FILE_SIZE_MB,
                 compression_level: int = COMPRESSION_LEVEL):
        
        self.exclude_dirs = set(exclude_dirs or EXCLUDE_DIRS)
        self.exclude_extensions = set(ext.lower() for ext in (exclude_extensions or EXCLUDE_EXTENSIONS))
        self.max_size_bytes = max_size_mb * 1024 * 1024
        self.compression_level = compression_level
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    def should_exclude_file(self, file_path: Path) -> Tuple[bool, str]:
        """Check if a file should be excluded based on configuration."""
        # Check file extension
        if file_path.suffix.lower() in self.exclude_extensions:
            return True, f"excluded extension: {file_path.suffix}"
        
        # Check file size
        try:
            file_size = file_path.stat().st_size
            if file_size > self.max_size_bytes:
                size_mb = file_size / (1024 * 1024)
                return True, f"file too large: {size_mb:.1f}MB"
        except OSError:
            return True, "cannot access file"
        
        return False, ""
    
    def should_exclude_dir(self, dir_path: Path) -> Tuple[bool, str]:
        """Check if a directory should be excluded."""
        dir_name = dir_path.name
        if dir_name in self.exclude_dirs:
            return True, f"excluded directory: {dir_name}"
        
        return False, ""
    
    def get_files_to_zip(self, source_dir: Path) -> List[Path]:
        """Get list of files to include in the zip, applying all filters."""
        files_to_zip = []
        excluded_count = 0
        
        self.logger.info(f"Scanning directory: {source_dir}")
        
        for root, dirs, files in os.walk(source_dir):
            root_path = Path(root)
            
            # Filter out excluded directories (modifies dirs in-place)
            dirs_to_remove = []
            for dir_name in dirs:
                dir_path = root_path / dir_name
                should_exclude, reason = self.should_exclude_dir(dir_path)
                if should_exclude:
                    dirs_to_remove.append(dir_name)
                    self.logger.debug(f"Excluding directory: {dir_path} ({reason})")
            
            for dir_name in dirs_to_remove:
                dirs.remove(dir_name)
            
            # Process files
            for file_name in files:
                file_path = root_path / file_name
                should_exclude, reason = self.should_exclude_file(file_path)
                
                if should_exclude:
                    excluded_count += 1
                    self.logger.debug(f"Excluding file: {file_path} ({reason})")
                else:
                    files_to_zip.append(file_path)
        
        self.logger.info(f"Found {len(files_to_zip)} files to zip, excluded {excluded_count} files")
        return files_to_zip
    
    def create_zip(self, 
                   source_dir: Path, 
                   output_path: Path, 
                   password: Optional[str] = None) -> bool:
        """Create a zip file from the source directory."""
        try:
            files_to_zip = self.get_files_to_zip(source_dir)
            
            if not files_to_zip:
                self.logger.warning("No files found to zip!")
                return False
            
            # Create output directory if it doesn't exist
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            self.logger.info(f"Creating zip file: {output_path}")
            
            with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED, 
                               compresslevel=self.compression_level) as zipf:
                
                # Set password if provided
                if password:
                    zipf.setpassword(password.encode('utf-8'))
                    self.logger.info("Password protection enabled")
                
                for file_path in files_to_zip:
                    # Calculate relative path for zip archive
                    rel_path = file_path.relative_to(source_dir)
                    
                    try:
                        zipf.write(file_path, rel_path)
                        self.logger.debug(f"Added: {rel_path}")
                    except Exception as e:
                        self.logger.error(f"Failed to add {file_path}: {e}")
            
            # Get final zip size
            zip_size_mb = output_path.stat().st_size / (1024 * 1024)
            self.logger.info(f"Zip created successfully: {output_path} ({zip_size_mb:.1f}MB)")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to create zip: {e}")
            return False
    
    def zip_directory(self, 
                     source_path: str, 
                     output_name: Optional[str] = None,
                     password: Optional[str] = None) -> Optional[Path]:
        """Main method to zip a directory."""
        source_dir = Path(source_path).resolve()
        
        if not source_dir.exists():
            self.logger.error(f"Source directory does not exist: {source_dir}")
            return None
        
        if not source_dir.is_dir():
            self.logger.error(f"Source path is not a directory: {source_dir}")
            return None
        
        # Generate output filename
        if output_name:
            zip_name = f"{output_name}.zip"
        else:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            zip_name = f"{source_dir.name}_{timestamp}.zip"
        
        # Determine output directory
        if OUTPUT_DIR:
            output_dir = Path(OUTPUT_DIR)
        else:
            output_dir = source_dir.parent
        
        output_path = output_dir / zip_name
        
        # Create the zip
        success = self.create_zip(source_dir, output_path, password)
        return output_path if success else None


def main():
    """Command line interface for QuickZipper."""
    parser = argparse.ArgumentParser(
        description="QuickZipper - Fast, configurable directory compression tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s ./dist
  %(prog)s ./my-website/dist -o website_backup
  %(prog)s ./project -p mypassword
  %(prog)s ./dist --verbose
        """
    )
    
    parser.add_argument('source', 
                       help='Source directory to zip')
    parser.add_argument('-o', '--output', 
                       help='Output filename (without .zip extension)')
    parser.add_argument('-p', '--password', 
                       help='Password for encryption')
    parser.add_argument('-v', '--verbose', 
                       action='store_true',
                       help='Enable verbose logging')
    
    args = parser.parse_args()
    
    # Set logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # Create zipper instance
    zipper = QuickZipper()
    
    # Use password from args or config
    password = args.password or DEFAULT_PASSWORD or None
    
    # Create zip
    result = zipper.zip_directory(
        source_path=args.source,
        output_name=args.output,
        password=password
    )
    
    if result:
        print(f"✅ Successfully created: {result}")
        sys.exit(0)
    else:
        print("❌ Failed to create zip file")
        sys.exit(1)


if __name__ == "__main__":
    main()